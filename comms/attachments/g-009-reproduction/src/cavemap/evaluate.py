"""Accuracy metrics against a reference (ground-truth or manual-survey) centerline."""
from __future__ import annotations

import numpy as np
from scipy.spatial import cKDTree


def centerline_error(est: np.ndarray, ref: np.ndarray) -> dict:
    """Symmetric nearest-point distances between two polylines (densified)."""
    def densify(p, step=0.1):
        out = [p[0]]
        for a, b in zip(p[:-1], p[1:]):
            n = max(1, int(np.linalg.norm(b - a) / step))
            out.extend(a + (b - a) * np.linspace(0, 1, n + 1)[1:, None])
        return np.array(out)

    e, r = densify(est), densify(ref)
    d_er = cKDTree(r).query(e)[0]   # how far each estimated point is from the reference
    d_re = cKDTree(e).query(r)[0]   # how much of the reference is covered
    length = lambda p: np.linalg.norm(np.diff(p, axis=0), axis=1).sum()
    return {
        "est_length_m": float(length(est)),
        "ref_length_m": float(length(ref)),
        "length_error_pct": float(100 * (length(est) - length(ref)) / length(ref)),
        "mean_dist_m": float(d_er.mean()),
        "p95_dist_m": float(np.percentile(d_er, 95)),
        "max_dist_m": float(d_er.max()),
        "ref_coverage_pct_within_1m": float(100 * (d_re < 1.0).mean()),
    }


def dimension_error(est_centers: np.ndarray, est_vals: np.ndarray,
                    ref_centerline: np.ndarray, ref_vals: np.ndarray) -> dict:
    """Compare width/height at estimated stations to the nearest reference sample."""
    idx = cKDTree(ref_centerline).query(est_centers)[1]
    err = est_vals - ref_vals[idx]
    rel = err / ref_vals[idx]
    return {
        "mean_abs_err_m": float(np.abs(err).mean()),
        "mean_rel_err_pct": float(100 * np.abs(rel).mean()),
        "p95_rel_err_pct": float(100 * np.percentile(np.abs(rel), 95)),
    }
