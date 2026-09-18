"""Cross-sections and plan-view wall outlines along a centerline."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.spatial import cKDTree


@dataclass
class Section:
    station: int
    center: np.ndarray       # (3,)
    tangent: np.ndarray      # (3,) unit
    right: np.ndarray        # (3,) unit, horizontal, perpendicular to tangent
    up: np.ndarray           # (3,) unit
    local2d: np.ndarray      # (K,2) section points as (right, up) coordinates in meters
    width: float             # horizontal extent
    height: float            # vertical extent
    left_wall: float         # distance from center to left wall (negative right-coord)
    right_wall: float
    floor: float             # signed up-coord of floor
    ceiling: float
    area: float              # approximate cross-section area (m^2) via 2D occupancy


def _frames(cl: np.ndarray):
    t = np.gradient(cl, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None] + 1e-12
    up0 = np.array([0.0, 0.0, 1.0])
    right = np.cross(t, up0)
    bad = np.linalg.norm(right, axis=1) < 1e-6
    right[bad] = np.array([1.0, 0.0, 0.0])
    right /= np.linalg.norm(right, axis=1)[:, None]
    up = np.cross(right, t)
    up /= np.linalg.norm(up, axis=1)[:, None]
    return t, right, up


def cross_sections(
    pts: np.ndarray,
    centerline: np.ndarray,
    slab: float = 0.3,
    max_radius: float = 30.0,
    cell: float = 0.1,
) -> list[Section]:
    """Slice the cloud with a slab of thickness `slab` perpendicular to the centerline at each station."""
    tree = cKDTree(pts)
    t, right, up = _frames(centerline)
    out = []
    for i, c in enumerate(centerline):
        idx = tree.query_ball_point(c, max_radius)
        if len(idx) < 10:
            continue
        p = pts[idx] - c
        along = p @ t[i]
        m = np.abs(along) <= slab / 2
        if m.sum() < 10:
            continue
        q = p[m]
        r = q @ right[i]
        u = q @ up[i]
        # keep only the connected blob around the center: points further than the first
        # big radial gap belong to neighbouring passages
        rad = np.hypot(r, u)
        order = np.argsort(rad)
        gaps = np.diff(rad[order])
        cut = np.where(gaps > 1.5)[0]
        if len(cut):
            keep = order[: cut[0] + 1]
            r, u = r[keep], u[keep]
        local = np.column_stack([r, u])
        # robust extents: ignore the outermost 1% of points (noise, roughness spikes)
        r_lo, r_hi = np.percentile(r, [1, 99])
        u_lo, u_hi = np.percentile(u, [1, 99])
        # area via 2D grid fill of the outline
        gi = np.floor((local - local.min(axis=0)) / cell).astype(int)
        shape = gi.max(axis=0) + 1
        occ = np.zeros(shape, bool)
        occ[gi[:, 0], gi[:, 1]] = True
        from scipy import ndimage

        filled = ndimage.binary_fill_holes(ndimage.binary_closing(occ, iterations=2))
        area = filled.sum() * cell * cell
        out.append(
            Section(
                station=i, center=c, tangent=t[i], right=right[i], up=up[i], local2d=local,
                width=float(r_hi - r_lo), height=float(u_hi - u_lo),
                left_wall=float(r_lo), right_wall=float(r_hi),
                floor=float(u_lo), ceiling=float(u_hi), area=float(area),
            )
        )
    return out


def plan_walls(sections: list[Section]) -> tuple[np.ndarray, np.ndarray]:
    """Left and right wall polylines in plan view (x, y) from section extents."""
    left, right = [], []
    for s in sections:
        left.append((s.center + s.left_wall * s.right)[:2])
        right.append((s.center + s.right_wall * s.right)[:2])
    return np.array(left), np.array(right)
