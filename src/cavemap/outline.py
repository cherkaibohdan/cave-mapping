"""Plan-view outlines for rooms and any passage shape (no centerline needed).

Cave cartographers draw walls roughly at waist height above the local floor, and often show the
maximum extent (drip line / overhangs) separately. We compute both from a point cloud:

  floor DEM   : per 2D cell, a low percentile of z, then hole-filled and smoothed
  wall band   : points whose height above the local floor is within [lo, hi] (default 0.4-1.6 m)
  wall outline: boundary of the filled occupancy of wall-band points
  max extent  : boundary of the filled occupancy of all points (drip line)
  low ceiling : cells where ceiling-minus-floor is below a threshold (crawl zones) -> flagged

Every outline is a list of closed polygons in metres. Nothing here assumes a tube.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy import ndimage
from skimage import measure


@dataclass
class PlanOutlines:
    cell: float
    origin: np.ndarray                 # (2,) xy of grid corner
    floor: np.ndarray                  # (nx, ny) floor elevation, NaN outside
    ceiling: np.ndarray                # (nx, ny)
    walls: list[np.ndarray]            # polygons (K,2) at wall-band height
    extent: list[np.ndarray]           # polygons of max extent (drip line)
    low_zones: list[np.ndarray]        # polygons where 0.3 m <= headroom < low_ceiling_m (crawls)
    open_zones: list[np.ndarray] = field(default_factory=list)  # one surface only: open to sky or roof unscanned
    stats: dict = field(default_factory=dict)


def _grid(xy, cell, origin, shape):
    ij = np.floor((xy - origin) / cell).astype(int)
    ij[:, 0] = np.clip(ij[:, 0], 0, shape[0] - 1)
    ij[:, 1] = np.clip(ij[:, 1], 0, shape[1] - 1)
    return ij


def _per_cell(ij, vals, shape, q):
    """percentile q of vals per cell (vectorised via sort)."""
    flat = ij[:, 0] * shape[1] + ij[:, 1]
    order = np.lexsort((vals, flat))
    flat, vals = flat[order], vals[order]
    out = np.full(shape[0] * shape[1], np.nan)
    starts = np.r_[0, np.flatnonzero(np.diff(flat)) + 1]
    ends = np.r_[starts[1:], len(flat)]
    k = (starts + (ends - starts - 1) * q).astype(int)
    out[flat[starts]] = vals[k]
    return out.reshape(shape)


def _polys(mask, cell, origin, min_area_m2):
    mask = np.pad(mask, 1)
    out = []
    for c in measure.find_contours(mask.astype(float), 0.5):
        P = (c - 1 + 0.5) * cell + origin
        x, y = P[:, 0], P[:, 1]
        area = 0.5 * abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))
        if area >= min_area_m2:
            out.append(P)
    return sorted(out, key=lambda P: -len(P))


def plan_outlines(pts: np.ndarray, cell: float = 0.1, band: tuple[float, float] = (0.4, 1.6),
                  low_ceiling_m: float = 1.0, close_m: float = 0.3, min_area_m2: float = 0.5) -> PlanOutlines:
    xy = pts[:, :2]
    origin = xy.min(0) - 2 * cell
    shape = tuple((np.ceil((xy.max(0) - origin) / cell) + 3).astype(int))
    ij = _grid(xy, cell, origin, shape)
    occ = np.zeros(shape, bool)
    occ[ij[:, 0], ij[:, 1]] = True
    it = max(1, int(round(close_m / cell)))
    extent_mask = ndimage.binary_fill_holes(ndimage.binary_closing(occ, iterations=it))

    # floor and ceiling surfaces
    floor = _per_cell(ij, pts[:, 2], shape, 0.05)
    ceil = _per_cell(ij, pts[:, 2], shape, 0.95)
    # fill floor holes by nearest valid cell, then smooth lightly (floor under breakdown is noisy)
    valid = np.isfinite(floor)
    idx = ndimage.distance_transform_edt(~valid, return_distances=False, return_indices=True)
    floor_f = floor[tuple(idx)]
    floor_f = ndimage.median_filter(floor_f, size=max(3, int(round(1.0 / cell)) | 1))
    ceil_f = ceil[tuple(ndimage.distance_transform_edt(~np.isfinite(ceil), return_distances=False, return_indices=True))]

    # wall band: height above the local floor (use the floor of the cell and its surroundings)
    hab = pts[:, 2] - floor_f[ij[:, 0], ij[:, 1]]
    in_band = (hab >= band[0]) & (hab <= band[1])
    wall_occ = np.zeros(shape, bool)
    wall_occ[ij[in_band, 0], ij[in_band, 1]] = True
    # the room interior at wall height is where the floor is walkable; walls enclose it
    walk = extent_mask & ((ceil_f - floor_f) >= band[0])
    walls_mask = ndimage.binary_fill_holes(ndimage.binary_closing(wall_occ | walk & ~wall_occ & False, iterations=it))
    # simpler robust definition: interior = walkable cells not separated from the room by wall points
    interior = ndimage.binary_opening(walk & ~ndimage.binary_dilation(wall_occ, iterations=1), iterations=1)
    lab, n = ndimage.label(interior)
    if n:
        sizes = ndimage.sum(interior, lab, range(1, n + 1))
        keep = np.isin(lab, np.flatnonzero(sizes >= 0.02 * sizes.max()) + 1)
        walls_mask = ndimage.binary_fill_holes(ndimage.binary_closing(ndimage.binary_dilation(keep, iterations=1), iterations=it))
    head = ceil_f - floor_f
    single = extent_mask & (head < 0.3)          # only one surface seen: sky, or roof out of range
    single = ndimage.binary_opening(single, iterations=2)
    low = extent_mask & (head >= 0.3) & (head < low_ceiling_m)
    low = ndimage.binary_opening(low, iterations=2)

    walls = _polys(walls_mask, cell, origin, min_area_m2)
    extent = _polys(extent_mask, cell, origin, min_area_m2)
    lowz = _polys(low, cell, origin, min_area_m2)
    openz = _polys(single, cell, origin, min_area_m2)
    area = lambda m: float(m.sum() * cell * cell)
    stats = {"extent_area_m2": round(area(extent_mask), 1), "wall_area_m2": round(area(walls_mask), 1),
             "low_ceiling_area_m2": round(area(low), 1), "open_or_unscanned_roof_m2": round(area(single), 1),
             "floor_relief_m": round(float(np.nanpercentile(floor, 98) - np.nanpercentile(floor, 2)), 2),
             "max_headroom_m": round(float(np.nanmax((ceil_f - floor_f)[extent_mask])), 2)}
    return PlanOutlines(cell, origin, np.where(extent_mask, floor_f, np.nan), np.where(extent_mask, ceil_f, np.nan),
                        walls, extent, lowz, openz, stats)


def _esc(t: str) -> str:
    return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def outlines_svg(path, po: PlanOutlines, px_per_m: float = 20.0, title: str = "") -> None:
    """Editable SVG in layers a cartographer expects: extent (dashed), walls (solid), low-ceiling zones,
    floor contours at 1 m, scale bar and north arrow. Layer ids match Illustrator/Inkscape layer names."""
    allp = np.vstack(po.extent + po.walls) if (po.extent or po.walls) else np.zeros((1, 2))
    mn, mx = allp.min(0) - 3, allp.max(0) + 3
    W, H = (mx - mn) * px_per_m
    T = lambda P: np.column_stack([(P[:, 0] - mn[0]) * px_per_m, (mx[1] - P[:, 1]) * px_per_m])
    d = lambda P: "M " + " L ".join(f"{a:.1f},{b:.1f}" for a, b in T(P)) + " Z"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="{W:.0f}" height="{H+40:.0f}" viewBox="0 0 {W:.0f} {H+40:.0f}">',
           '<rect width="100%" height="100%" fill="white"/>']
    out.append('<g id="extent" inkscape:groupmode="layer" inkscape:label="extent (drip line)" fill="none" stroke="#777" stroke-width="1" stroke-dasharray="5,4">')
    out += [f'<path d="{d(P)}"/>' for P in po.extent] + ['</g>']
    out.append('<g id="open-roof" inkscape:groupmode="layer" inkscape:label="no roof detected (open to sky or unscanned)" fill="#f5b700" fill-opacity="0.12" stroke="#b58700" stroke-width="0.8" stroke-dasharray="2,2">')
    out += [f'<path d="{d(P)}"/>' for P in po.open_zones] + ['</g>']
    out.append('<g id="low-ceiling" inkscape:groupmode="layer" inkscape:label="low ceiling (under 1 m)" fill="#d6336c" fill-opacity="0.12" stroke="#d6336c" stroke-width="0.8">')
    out += [f'<path d="{d(P)}"/>' for P in po.low_zones] + ['</g>']
    # floor contours
    fl = po.floor
    if np.isfinite(fl).any():
        levels = np.arange(np.floor(np.nanmin(fl)), np.ceil(np.nanmax(fl)) + 1, 1.0)
        out.append('<g id="floor-contours" inkscape:groupmode="layer" inkscape:label="floor contours 1 m" fill="none" stroke="#2a9daa" stroke-width="0.6" opacity="0.7">')
        f2 = np.where(np.isfinite(fl), fl, np.nanmin(fl) - 10)
        for lv in levels:
            for c in measure.find_contours(f2, lv):
                P = (c + 0.5) * po.cell + po.origin
                if len(P) > 6:
                    out.append(f'<path d="{d(P)[:-2]}"/>')
        out.append('</g>')
    out.append('<g id="walls" inkscape:groupmode="layer" inkscape:label="walls (0.4-1.6 m above floor)" fill="none" stroke="black" stroke-width="2">')
    out += [f'<path d="{d(P)}"/>' for P in po.walls] + ['</g>']
    # scale bar 5 m and north arrow
    sb = 5 * px_per_m
    out.append(f'<g id="furniture" inkscape:groupmode="layer" inkscape:label="scale and north" font-family="sans-serif" font-size="11">'
               f'<line x1="20" y1="{H+20:.0f}" x2="{20+sb:.0f}" y2="{H+20:.0f}" stroke="black" stroke-width="3"/>'
               f'<text x="{20+sb/2:.0f}" y="{H+35:.0f}" text-anchor="middle">5 m</text>'
               f'<path d="M {W-30:.0f},20 L {W-38:.0f},40 L {W-22:.0f},40 Z" fill="black"/><text x="{W-34:.0f}" y="55">N*</text>'
               f'<text x="20" y="16">{_esc(title)} draft from scan. N* = scan frame north, not verified. Verify before use.</text></g>')
    out.append('</svg>')
    open(path, "w").write("\n".join(out))
