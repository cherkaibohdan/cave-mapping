"""Centerline extraction from a cave point cloud.

Baseline approach (robust, no training data):
  1. Voxelize the cloud into an occupancy grid at `voxel` meters.
  2. Fill the passage interior: the walls form a closed-ish shell; we flood-fill the
     exterior and take the complement, so the passage volume becomes solid.
  3. 3D thin the solid volume to a one-voxel-wide skeleton (Lee et al. 1994 via skimage).
  4. Turn skeleton voxels into a graph (26-connectivity), prune short spurs, and pull out
     the main path(s). Each path becomes a polyline centerline.
  5. Smooth and resample to a fixed station spacing.

Limitations to fix later: open-ended passages leak during flood fill (handled by padding
and treating boundary-connected air as exterior), very large caves need tiling, and
multi-level overlapping passages come out as a branching graph that needs naming.
"""
from __future__ import annotations

from dataclasses import dataclass

import networkx as nx
import numpy as np
from scipy import ndimage
from scipy.interpolate import splprep, splev
from skimage.morphology import skeletonize


@dataclass
class Centerline:
    paths: list[np.ndarray]     # list of (K,3) polylines in world meters, longest first
    graph: nx.Graph             # skeleton graph, node attr 'xyz'
    voxel: float


def _voxelize(pts: np.ndarray, voxel: float, pad: int = 3):
    origin = pts.min(axis=0) - pad * voxel
    ijk = np.floor((pts - origin) / voxel).astype(np.int64)
    shape = ijk.max(axis=0) + 1 + pad
    grid = np.zeros(shape, dtype=bool)
    grid[ijk[:, 0], ijk[:, 1], ijk[:, 2]] = True
    return grid, origin


def _fill_interior(wall: np.ndarray, close_iter: int = 1) -> np.ndarray:
    """Solid passage volume = everything not reachable from outside through non-wall voxels."""
    if close_iter > 0:
        wall = ndimage.binary_closing(wall, iterations=close_iter)
    air = ~wall
    labels, n = ndimage.label(air)
    # any air label touching the grid boundary is exterior
    border = np.unique(
        np.concatenate(
            [
                labels[0].ravel(), labels[-1].ravel(),
                labels[:, 0].ravel(), labels[:, -1].ravel(),
                labels[:, :, 0].ravel(), labels[:, :, -1].ravel(),
            ]
        )
    )
    exterior = np.isin(labels, border[border != 0])
    solid = ~exterior
    # remove tiny disconnected blobs (noise), keep components above 0.5% of the largest
    lab, n = ndimage.label(solid)
    if n > 1:
        sizes = ndimage.sum(solid, lab, range(1, n + 1))
        keep = np.where(sizes >= 0.005 * sizes.max())[0] + 1
        solid = np.isin(lab, keep)
    return solid


def _skeleton_graph(skel: np.ndarray, origin: np.ndarray, voxel: float) -> nx.Graph:
    coords = np.argwhere(skel)
    index = {tuple(c): i for i, c in enumerate(coords)}
    g = nx.Graph()
    for i, c in enumerate(coords):
        g.add_node(i, xyz=origin + (c + 0.5) * voxel)
    offsets = [np.array(o) for o in np.ndindex(3, 3, 3) if o != (1, 1, 1)]
    for c in coords:
        i = index[tuple(c)]
        for o in offsets:
            j = index.get(tuple(c + o - 1))
            if j is not None and j > i:
                g.add_edge(i, j, weight=float(np.linalg.norm(o - 1)) * voxel)
    return g


def _prune_spurs(g: nx.Graph, min_len: float) -> nx.Graph:
    """Iteratively remove leaf branches shorter than min_len meters."""
    g = g.copy()
    changed = True
    while changed:
        changed = False
        leaves = [n for n in g.nodes if g.degree(n) == 1]
        for leaf in leaves:
            if leaf not in g:
                continue
            path = [leaf]
            cur = leaf
            length = 0.0
            while True:
                nbrs = [n for n in g.neighbors(cur) if n not in path]
                if len(nbrs) != 1:
                    break
                nxt = nbrs[0]
                length += g.edges[cur, nxt]["weight"]
                if g.degree(nxt) != 2:
                    break
                path.append(nxt)
                cur = nxt
            if length < min_len and len(path) < g.number_of_nodes():
                g.remove_nodes_from(path)
                changed = True
    return g


def _longest_path(g: nx.Graph) -> list[int]:
    """Approximate diameter path: double sweep from an arbitrary leaf."""
    if g.number_of_nodes() == 0:
        return []
    start = next(iter(g.nodes))
    d = nx.single_source_dijkstra_path_length(g, start)
    a = max(d, key=d.get)
    d2, paths = nx.single_source_dijkstra(g, a)
    b = max(d2, key=d2.get)
    return paths[b]


def _smooth_resample(xyz: np.ndarray, spacing: float, smooth: float) -> np.ndarray:
    if len(xyz) < 4:
        return xyz
    # remove duplicate consecutive points
    keep = np.r_[True, np.linalg.norm(np.diff(xyz, axis=0), axis=1) > 1e-9]
    xyz = xyz[keep]
    seg = np.linalg.norm(np.diff(xyz, axis=0), axis=1)
    total = seg.sum()
    u = np.concatenate([[0], np.cumsum(seg)]) / total
    k = min(3, len(xyz) - 1)
    tck, _ = splprep(xyz.T, u=u, s=smooth * len(xyz), k=k)
    n = max(2, int(total / spacing) + 1)
    out = np.array(splev(np.linspace(0, 1, n), tck)).T
    return out


def _extend_ends(path: np.ndarray, pts: np.ndarray, step: float, slab: float = 0.5,
                 min_pts: int = 15, max_extend: float = 30.0) -> np.ndarray:
    """Skeletonization shrinks a path away from passage ends. Walk each end forward along its
    tangent, re-centering on the local point slab, until the slab is empty."""
    from scipy.spatial import cKDTree

    tree = cKDTree(pts)
    radius = 15.0

    def extend(p, direction):
        added = []
        cur = p.copy()
        dist = 0.0
        while dist < max_extend:
            nxt = cur + direction * step
            idx = tree.query_ball_point(nxt, radius)
            if len(idx) < min_pts:
                break
            q = pts[idx] - nxt
            along = q @ direction
            m = np.abs(along) <= slab
            if m.sum() < min_pts:
                break
            # re-center laterally on the slab's centroid, keep moving along direction
            lateral = q[m] - np.outer(q[m] @ direction, direction)
            nxt = nxt + lateral.mean(axis=0) * 0.5
            added.append(nxt)
            cur = nxt
            dist += step
        return added

    t0 = path[0] - path[1]
    t0 /= np.linalg.norm(t0) + 1e-12
    t1 = path[-1] - path[-2]
    t1 /= np.linalg.norm(t1) + 1e-12
    head = extend(path[0], t0)[::-1]
    tail = extend(path[-1], t1)
    parts = [np.array(head).reshape(-1, 3), path, np.array(tail).reshape(-1, 3)]
    return np.vstack([q for q in parts if len(q)])


def recenter(path: np.ndarray, pts: np.ndarray, slab: float = 0.5, radius: float = 20.0,
             iters: int = 3, damping: float = 0.7, return_widths: bool = False):
    """Pull each path point toward the centroid of the passage cross-section around it.
    Skeletons zigzag in wide passages; this removes the lateral bias and the excess length."""
    from scipy.spatial import cKDTree

    tree = cKDTree(pts)
    out = path.copy()
    widths = np.full(len(path), np.nan)
    for _ in range(iters):
        t = np.gradient(out, axis=0)
        t /= np.linalg.norm(t, axis=1)[:, None] + 1e-12
        new = out.copy()
        for i, c in enumerate(out):
            idx = tree.query_ball_point(c, radius)
            if len(idx) < 20:
                continue
            q = pts[idx] - c
            m = np.abs(q @ t[i]) <= slab
            if m.sum() < 20:
                continue
            lateral = q[m] - np.outer(q[m] @ t[i], t[i])
            # keep the contiguous blob around the current center (drop neighbouring passages)
            rad = np.linalg.norm(lateral, axis=1)
            order = np.argsort(rad)
            gaps = np.diff(rad[order])
            cut = np.where(gaps > 1.5)[0]
            if len(cut):
                lateral = lateral[order[: cut[0] + 1]]
            # centroid of the wall ring approximates the section center; use the midpoint of
            # the extents instead, which is less biased when one wall is denser than the other
            mid = (lateral.max(axis=0) + lateral.min(axis=0)) / 2
            new[i] = c + damping * mid
            # horizontal extent of the section = passage width estimate
            horiz = lateral - np.outer(lateral[:, 2], [0, 0, 1.0])
            widths[i] = np.linalg.norm(horiz, axis=1).max() * 2
        out = new
    return (out, widths) if return_widths else out


def _gaussian_smooth_path(xyz: np.ndarray, sigma_m: np.ndarray | float, step: float = 1.0) -> np.ndarray:
    """Resample a polyline at `step` metres and smooth each coordinate with a Gaussian along arc length.
    sigma_m may vary per input vertex (e.g. half the local passage width); it is interpolated."""
    seg = np.linalg.norm(np.diff(xyz, axis=0), axis=1)
    arc = np.concatenate([[0], np.cumsum(seg)])
    if arc[-1] < 2 * step:
        return xyz
    u = np.arange(0, arc[-1], step)
    dense = np.column_stack([np.interp(u, arc, xyz[:, i]) for i in range(3)])
    sig = np.interp(u, arc, np.broadcast_to(sigma_m, len(xyz))) if np.ndim(sigma_m) else np.full(len(u), float(sigma_m))
    sig = np.clip(np.nan_to_num(sig, nan=np.nanmedian(sig) if np.isfinite(sig).any() else step), step / 2, 50)
    out = np.empty_like(dense)
    for i in range(len(u)):
        w = np.exp(-0.5 * ((u - u[i]) / sig[i]) ** 2)
        w /= w.sum()
        out[i] = w @ dense
    # keep the true endpoints (Gaussian pulls ends inward)
    out[0], out[-1] = dense[0], dense[-1]
    return out


def extract_centerline(
    pts: np.ndarray,
    voxel: float = 0.5,
    station_spacing: float = 5.0,
    min_branch_m: float | None = None,
    n_paths: int = 1,
    smooth: float | None = None,
    recenter_radius: float = 20.0,
) -> Centerline:
    """Extract centerline polyline(s) from a wall point cloud.

    voxel: grid resolution in meters. 0.3-0.5 works for walking passages; use smaller for
      crawls but memory grows as 1/voxel^3.
    station_spacing: output station interval in meters.
    min_branch_m: prune skeleton spurs shorter than this (default 4*voxel... scaled by passage size).
    n_paths: how many main paths to return (1 = trunk only).
    """
    grid, origin = _voxelize(pts, voxel)
    solid = _fill_interior(grid)
    if solid.sum() == 0:
        raise RuntimeError("interior fill produced nothing; try a larger voxel or check the cloud is a closed passage")
    skel = skeletonize(solid)
    g = _skeleton_graph(skel, origin, voxel)
    if min_branch_m is None:
        # spurs shorter than roughly a passage width are noise
        min_branch_m = max(4 * voxel, 0.5 * np.cbrt(solid.sum()) * voxel * 0.3)
    g = _prune_spurs(g, min_branch_m)

    paths = []
    work = g.copy()
    for _ in range(n_paths):
        if work.number_of_nodes() == 0:
            break
        comp = max(nx.connected_components(work), key=len)
        sub = work.subgraph(comp).copy()
        nodes = _longest_path(sub)
        if len(nodes) < 2:
            break
        xyz = np.array([sub.nodes[n]["xyz"] for n in nodes])
        xyz = _extend_ends(xyz, pts, step=voxel)
        # coarse smooth to kill voxel zigzag, recenter on the passage (measuring width), then final smooth
        xyz = _smooth_resample(xyz, max(voxel, station_spacing / 2), 0.05)
        xyz, widths = recenter(xyz, pts, slab=max(0.5, voxel), radius=recenter_radius, return_widths=True)
        if smooth is None:
            # Principled rule: average the line over one local passage width (sigma = width/2).
            xyz = _gaussian_smooth_path(xyz, sigma_m=widths / 2.0, step=1.0)
            paths.append(_smooth_resample(xyz, station_spacing, 0.0))
        else:
            paths.append(_smooth_resample(xyz, station_spacing, smooth))
        work.remove_nodes_from(nodes)
    return Centerline(paths=paths, graph=g, voxel=voxel)
