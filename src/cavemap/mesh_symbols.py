"""Reviewable candidates backed by observed mesh geometry, never decorative rocks.

Surface roles are geometric hypotheses. Smoothness does not identify sediment or
rock material, and a protrusion is not proof of a detached breakdown block.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import hashlib

import numpy as np
from scipy import ndimage
from shapely.geometry import Polygon
from shapely.ops import unary_union
from skimage import measure

from .outline import _grid, _per_cell


@dataclass
class Candidate:
    id: str
    kind: str
    points: np.ndarray
    holes: list[np.ndarray] = field(default_factory=list)
    directions: np.ndarray | None = None
    evidence: dict = field(default_factory=dict)


@dataclass
class MeshCandidates:
    features: list[Candidate]
    floor: np.ndarray
    ceiling: np.ndarray
    floor_support: np.ndarray
    ceiling_support: np.ndarray
    origin: np.ndarray
    cell: float
    stats: dict
    warnings: list[str]


def _id(kind, points):
    key = np.round(points, 5).astype('<f8').tobytes()
    return kind + '-' + hashlib.sha256(key).hexdigest()[:12]


def _surface_grid(points, shape, origin, cell):
    if len(points) == 0:
        return np.full(shape, np.nan), np.zeros(shape, bool)
    ij = _grid(points[:, :2], cell, origin, shape)
    grid = _per_cell(ij, points[:, 2], shape, 0.5)
    return grid, np.isfinite(grid)


def _near_fill(grid, max_distance_cells):
    valid = np.isfinite(grid)
    if not valid.any():
        return np.zeros_like(grid), valid
    dist, nearest = ndimage.distance_transform_edt(~valid, return_indices=True)
    return grid[tuple(nearest)], dist <= max_distance_cells


def _local_floor_reference(surface, support, cell, window):
    """Robust local plane, including at scan edges and beside missing samples.

    A median filter of nearest-filled heights creates a false ridge where an
    inclined plane ends. Weighted plane moments instead reproduce any observed
    planar slope without assuming flat terrain outside the scan. Positive
    protrusions are downweighted on subsequent passes, not erased from data.
    """
    size = max(3, int(round(window / cell)) | 1)
    x, y = np.meshgrid(np.arange(surface.shape[0]) * cell,
                       np.arange(surface.shape[1]) * cell, indexing='ij')
    z = np.where(support, surface, 0.)
    weights = support.astype(float)
    reference = np.zeros_like(surface)
    for _ in range(3):
        filt = lambda a: ndimage.uniform_filter(a, size=size, mode='constant')
        mass = filt(weights)
        mean = lambda a: filt(weights * a) / np.maximum(mass, 1e-12)
        mx, my, mz = mean(x), mean(y), mean(z)
        xx, yy, xy = mean(x*x) - mx*mx, mean(y*y) - my*my, mean(x*y) - mx*my
        xz, yz = mean(x*z) - mx*mz, mean(y*z) - my*mz
        det = xx*yy - xy*xy
        good = (mass > 0.03) & (det > 1e-10)
        a = np.divide(xz*yy-yz*xy, det, out=np.zeros_like(det), where=good)
        b = np.divide(yz*xx-xz*xy, det, out=np.zeros_like(det), where=good)
        reference = mz + a*(x-mx) + b*(y-my)
        residual = z - reference
        weights = support * np.minimum(1., 0.06 / np.maximum(residual, 0.06))
    return reference


def _clip_triangle(triangle, values, level):
    """Linearly clip an observed 3-D face at a residual threshold in plan view."""
    out = []
    for i in range(3):
        a, b = triangle[i], triangle[(i + 1) % 3]
        va, vb = values[i], values[(i + 1) % 3]
        ina, inb = va >= level, vb >= level
        if ina:
            out.append(a[:2])
        if ina != inb:
            t = (level - va) / (vb - va)
            out.append((a + t * (b - a))[:2])
    return np.asarray(out)


def _gradient_changes(surface, support, origin, cell, kind, min_step=0.18):
    """Observed steep height transitions; ticks always face lower elevation.

    Contours are clipped to supported cells with steep gradients. Their geometry
    is a candidate boundary, not a statement of geological cause.
    """
    if support.sum() < 9:
        return []
    filled, near = _near_fill(surface, 1.5)
    sm = ndimage.gaussian_filter(filled, 0.65)
    gx, gy = np.gradient(sm, cell)
    steep = (np.hypot(gx, gy) * cell > min_step / 2) & support
    if not steep.any():
        return []
    lo, hi = np.percentile(filled[support], [1, 99])
    features = []
    for level in np.arange(np.floor(lo / 0.4) * 0.4 + 0.2, hi, 0.4):
        for contour in measure.find_contours(sm, level):
            ij = np.clip(np.round(contour).astype(int), 0, np.array(sm.shape) - 1)
            good = steep[ij[:, 0], ij[:, 1]] & near[ij[:, 0], ij[:, 1]]
            labels, count = ndimage.label(good)
            for label in range(1, count + 1):
                selection = labels == label
                p = (contour[selection] + 0.5) * cell + origin
                if len(p) < 3 or np.linalg.norm(np.diff(p, axis=0), axis=1).sum() < 0.4:
                    continue
                idx = ij[selection]
                down = -np.column_stack((gx[idx[:, 0], idx[:, 1]], gy[idx[:, 0], idx[:, 1]]))
                down /= np.maximum(np.linalg.norm(down, axis=1)[:, None], 1e-12)
                features.append(Candidate(_id(kind, p), kind, p, directions=down,
                                          evidence={'method': 'supported-mesh-height-transition',
                                                    'level_model_m': float(level), 'status': 'candidate'}))
    return features


def detect_mesh_candidates(mesh, classification, sampled_points, sampled_faces,
                           cell=0.08, prominence=0.12, background_window=1.5,
                           max_grid_cells=2_000_000) -> MeshCandidates:
    """Detect observed protrusion footprints and surface-change candidates.

    Faces with ambiguous surface roles are excluded. Roles are queried at face
    centroids, so an unresolved change inside a large triangle can be missed.
    Footprints are unions of *clipped original triangles*, not random symbols.
    The scale parameters are model metres; physical calibration is external.
    """
    if not np.isfinite(cell) or cell <= 0 or prominence <= 0 or background_window <= cell:
        raise ValueError('cell/prominence must be positive; background_window must exceed cell')
    origin = mesh.vertices[:, :2].min(0) - cell
    shape = tuple((np.ceil((mesh.vertices[:, :2].max(0) - origin) / cell) + 2).astype(int))
    if np.prod(shape, dtype=np.int64) > max_grid_cells:
        raise ValueError('candidate raster exceeds cell budget; increase --cell or crop the mesh')
    fp = sampled_points[classification.floor[sampled_faces]]
    cp = sampled_points[classification.ceiling[sampled_faces]]
    floor, fs = _surface_grid(fp, shape, origin, cell)
    ceiling, cs = _surface_grid(cp, shape, origin, cell)
    filled, near = _near_fill(floor, 0.2 / cell)
    size = max(3, int(round(background_window / cell)) | 1)
    baseline = _local_floor_reference(floor, fs, cell, background_window)
    vertex_ij = (mesh.vertices[:, :2] - origin) / cell - 0.5
    local_base = ndimage.map_coordinates(baseline, vertex_ij.T, order=1, mode='nearest')
    residual = mesh.vertices[:, 2] - local_base
    face_values = residual[mesh.faces]
    mask = classification.floor & (face_values.max(1) >= prominence)
    # Stay inside actual sampled floor support, with only a bounded sampling-gap fill.
    centers_ij = _grid(mesh.face_centers[:, :2], cell, origin, shape)
    mask &= near[centers_ij[:, 0], centers_ij[:, 1]]
    # Boundary extrapolation can create false bumps on slopes. Require floor
    # support around each candidate's centre at the reference scale.
    context = ndimage.uniform_filter(fs.astype(float), size=size)
    mask &= context[centers_ij[:, 0], centers_ij[:, 1]] >= 0.45
    pieces = []
    for f in np.flatnonzero(mask):
        p = _clip_triangle(mesh.vertices[mesh.faces[f]], face_values[f], prominence)
        if len(p) >= 3:
            polygon = Polygon(p)
            if polygon.is_valid and polygon.area > 1e-9:
                pieces.append(polygon)
    features = []
    if pieces:
        union = unary_union(pieces)
        polygons = [union] if union.geom_type == 'Polygon' else list(union.geoms)
        polygons = sorted(polygons, key=lambda p: (p.centroid.x, p.centroid.y))
        for polygon in polygons:
            if polygon.geom_type != 'Polygon' or not 0.006 <= polygon.area <= 4.0:
                continue
            # Simplification removes sub-cell mesh noise; the original projected
            # boundary remains in the same place within this explicit tolerance.
            polygon = polygon.simplify(cell * 0.2, preserve_topology=True)
            points = np.asarray(polygon.exterior.coords)
            kind = 'breakdown' if polygon.area >= 0.04 else 'rubble'
            features.append(Candidate(_id(kind, points), kind, points,
                                      holes=[np.asarray(r.coords) for r in polygon.interiors],
                                      evidence={'method': 'projected-observed-triangle-protrusion',
                                                'status': 'candidate', 'area_model_m2': float(polygon.area),
                                                'threshold_model_m': prominence,
                                                'boundary_tolerance_model_m': cell * 0.2,
                                                'semantic_note': 'raised floor surface; rock identity unverified'}))
    # Suppress change marks around protrusions already represented as footprints.
    bumps = (filled - baseline) >= prominence
    transition_support = fs & ~ndimage.binary_dilation(bumps, iterations=2)
    features.extend(_gradient_changes(floor, transition_support, origin, cell, 'floor-change'))
    features.extend(_gradient_changes(ceiling, cs, origin, cell, 'ceiling-change'))
    counts = {kind: sum(f.kind == kind for f in features)
              for kind in ('breakdown', 'rubble', 'floor-change', 'ceiling-change')}
    warnings = ['All surface features are candidates; material and geological origin are unverified.',
                'Stacked or unobserved surfaces can be omitted; absence of a candidate is not absence of a feature.']
    if not fs.any():
        warnings.append('No confidently paired floor surface; floor candidates omitted.')
    return MeshCandidates(features, floor, ceiling, fs, cs, origin, cell,
                          {**counts, 'floor_support_model_m2': float(fs.sum() * cell ** 2),
                           'ceiling_support_model_m2': float(cs.sum() * cell ** 2),
                           'candidate_method': 'mesh-protrusions-v1'}, warnings)
