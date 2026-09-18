"""Branching cave networks: reduce the skeleton graph to junctions and branches, clean each branch,
and emit a station network that survey software can load with shared junction stations.

A Branch is a polyline between two key nodes (junction or dead end). Stations along a branch are
named  <branch>.<i>; junction stations are shared and named J<k>. Dead ends are the branch's own
last station. Every junction appears once in the survey file, so the legs form a connected graph.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import networkx as nx
import numpy as np

from .centerline import (_voxelize, _fill_interior, _skeleton_graph, _prune_spurs, _extend_ends,
                         _smooth_resample, recenter, _gaussian_smooth_path)
from skimage.morphology import skeletonize


@dataclass
class Branch:
    name: str
    start_key: str            # junction id or "end"
    end_key: str
    xyz: np.ndarray           # (K,3) stations including both end points
    widths: np.ndarray | None = None


@dataclass
class Network:
    branches: list[Branch]
    junctions: dict[str, np.ndarray]     # junction id -> xyz
    graph: nx.Graph
    dropped_m: float = 0.0               # total skeleton length pruned as spurs (report, do not hide)

    def total_length(self) -> float:
        return float(sum(np.linalg.norm(np.diff(b.xyz, axis=0), axis=1).sum() for b in self.branches))

    def station_list(self) -> list[tuple[str, np.ndarray]]:
        out = [(f"J{k}", p) for k, p in self.junctions.items()]
        for b in self.branches:
            inner = b.xyz[1:-1] if b.start_key != "end" else b.xyz[:-1]
            inner = inner if b.end_key != "end" else (b.xyz[1:] if b.start_key != "end" else b.xyz)
            for i, p in enumerate(inner):
                out.append((f"{b.name}.{i}", p))
        return out


def _key_nodes(g: nx.Graph) -> list[int]:
    return [n for n in g.nodes if g.degree(n) != 2]


def _walk_branches(g: nx.Graph) -> list[tuple[int, int, list[int]]]:
    """Split a skeleton graph into paths between key nodes (degree != 2). Cycles without key nodes
    are broken at an arbitrary node."""
    keys = set(_key_nodes(g))
    if not keys:  # pure loop
        keys = {next(iter(g.nodes))}
    seen_edges = set()
    branches = []
    for k in keys:
        for nb in g.neighbors(k):
            e = frozenset((k, nb))
            if e in seen_edges:
                continue
            path = [k, nb]
            seen_edges.add(e)
            prev, cur = k, nb
            while cur not in keys:
                nxt = [n for n in g.neighbors(cur) if n != prev]
                if not nxt:
                    break
                nxt = nxt[0]
                e = frozenset((cur, nxt))
                if e in seen_edges:
                    break
                seen_edges.add(e)
                path.append(nxt)
                prev, cur = cur, nxt
            branches.append((path[0], path[-1], path))
    return branches


def extract_network(pts: np.ndarray, voxel: float = 0.5, station_spacing: float = 5.0,
                    min_branch_m: float | None = None, recenter_radius: float = 20.0) -> Network:
    grid, origin = _voxelize(pts, voxel)
    solid = _fill_interior(grid)
    if solid.sum() == 0:
        raise RuntimeError("interior fill produced nothing")
    skel = skeletonize(solid)
    g = _skeleton_graph(skel, origin, voxel)
    total_before = sum(d["weight"] for _, _, d in g.edges(data=True))
    if min_branch_m is None:
        min_branch_m = max(4 * voxel, 0.5 * np.cbrt(solid.sum()) * voxel * 0.3)
    g = _prune_spurs(g, min_branch_m)
    # keep the largest component only; report what was dropped
    comp = max(nx.connected_components(g), key=len)
    g = g.subgraph(comp).copy()
    total_after = sum(d["weight"] for _, _, d in g.edges(data=True))

    raw = _walk_branches(g)
    # Junction clusters: skeletons produce several degree-3 nodes within a voxel or two of a real junction.
    # Union key nodes joined by short skeleton paths (or lying close together) into one junction.
    key_nodes = [n for n in _key_nodes(g) if g.degree(n) >= 3]
    parent = {n: n for n in key_nodes}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    merge_len = max(min_branch_m, 3 * voxel)
    for a, b, nodes in raw:
        if a in parent and b in parent:
            L = sum(g.edges[u, v]["weight"] for u, v in zip(nodes[:-1], nodes[1:]))
            if L < merge_len:
                union(a, b)
    for i, a in enumerate(key_nodes):
        for b in key_nodes[i + 1:]:
            if np.linalg.norm(g.nodes[a]["xyz"] - g.nodes[b]["xyz"]) < merge_len:
                union(a, b)
    roots = sorted({find(n) for n in key_nodes})
    root_id = {r: k for k, r in enumerate(roots)}
    jid = {n: root_id[find(n)] for n in key_nodes}
    junctions = {}
    for k, r in enumerate(roots):
        members = [n for n in key_nodes if find(n) == r]
        junctions[k] = np.mean([g.nodes[n]["xyz"] for n in members], axis=0)

    branches = []
    for bi, (a, b, nodes) in enumerate(raw):
        xyz = np.array([g.nodes[n]["xyz"] for n in nodes])
        if len(xyz) < 2:
            continue
        # skip skeleton fragments inside a merged junction cluster
        if a in jid and b in jid and jid[a] == jid[b]:
            L = np.linalg.norm(np.diff(xyz, axis=0), axis=1).sum()
            if L < 2 * merge_len:
                continue
        # extend only free ends, then coarse smooth, recenter, width-based smooth
        a_end = g.degree(a) == 1
        b_end = g.degree(b) == 1
        if a_end or b_end:
            ext = _extend_ends(xyz, pts, step=voxel)
            # _extend_ends extends both ends; keep only the free-end extensions
            if not a_end:
                ext = ext[np.argmin(np.linalg.norm(ext - xyz[0], axis=1)):]
            if not b_end:
                ext = ext[: np.argmin(np.linalg.norm(ext - xyz[-1], axis=1)) + 1]
            xyz = ext
        if len(xyz) >= 4:
            xyz = _smooth_resample(xyz, max(voxel, station_spacing / 2), 0.05)
        xyz, widths = recenter(xyz, pts, slab=max(0.5, voxel), radius=recenter_radius, return_widths=True)
        if len(xyz) >= 4:
            xyz = _gaussian_smooth_path(xyz, sigma_m=widths / 2.0, step=1.0)
            xyz = _smooth_resample(xyz, station_spacing, 0.0)
        # pin junction ends to the shared junction coordinate
        if not a_end:
            xyz[0] = junctions[jid[a]]
        if not b_end:
            xyz[-1] = junctions[jid[b]]
        branches.append(Branch(name=f"B{bi}", start_key=("end" if a_end else f"{jid[a]}"),
                               end_key=("end" if b_end else f"{jid[b]}"), xyz=xyz, widths=widths))
    # order branches longest first so the trunk is B0 in reports
    branches.sort(key=lambda b: -np.linalg.norm(np.diff(b.xyz, axis=0), axis=1).sum())
    for i, b in enumerate(branches):
        b.name = f"B{i}"
    return Network(branches=branches, junctions=junctions, graph=g, dropped_m=float(total_before - total_after))
