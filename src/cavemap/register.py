"""Register a scan to an existing survey.

Two modes:
  1. Station-based (preferred): the user supplies matched pairs (scan point -> survey station), for
     example by clicking flagged stations in the cloud, or by dwell events in the SLAM trajectory.
     We solve a similarity transform (rotation, translation, optional uniform scale) by Umeyama and
     report per-station residuals. Scale is allowed because phone LiDAR shows 2-5% scale drift.
  2. Geometry-only (fallback): align our extracted centerline to the survey centerline with
     PCA initialisation + point-to-point ICP. Reported separately and labeled as such, because the
     fit itself is not independent evidence of accuracy.

Non-rigid (piecewise) correction of drifted SLAM scans is the next step and is not implemented.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.spatial import cKDTree


@dataclass
class Transform:
    R: np.ndarray       # 3x3
    t: np.ndarray       # 3
    s: float            # uniform scale
    residuals: np.ndarray | None = None   # per control point, meters
    method: str = "stations"

    def apply(self, pts: np.ndarray) -> np.ndarray:
        return (self.s * (pts @ self.R.T)) + self.t

    @property
    def rms(self) -> float:
        return float(np.sqrt(np.mean(self.residuals ** 2))) if self.residuals is not None else float("nan")

    def report(self) -> dict:
        yaw = float(np.degrees(np.arctan2(self.R[1, 0], self.R[0, 0])))
        return {
            "method": self.method, "scale": round(self.s, 5), "scale_pct": round(100 * (self.s - 1), 2),
            "yaw_deg": round(yaw, 3), "translation_m": self.t.round(3).tolist(),
            "n_control": int(len(self.residuals)) if self.residuals is not None else 0,
            "rms_m": round(self.rms, 3),
            "max_m": round(float(self.residuals.max()), 3) if self.residuals is not None else None,
            "residuals_m": self.residuals.round(3).tolist() if self.residuals is not None else None,
        }


def umeyama(src: np.ndarray, dst: np.ndarray, with_scale: bool = True) -> Transform:
    """Least-squares similarity transform mapping src -> dst (Umeyama 1991). Needs >= 3 pairs."""
    src = np.asarray(src, float); dst = np.asarray(dst, float)
    assert len(src) == len(dst) >= 3, "need at least 3 matched stations"
    mu_s, mu_d = src.mean(0), dst.mean(0)
    xs, xd = src - mu_s, dst - mu_d
    cov = xd.T @ xs / len(src)
    U, D, Vt = np.linalg.svd(cov)
    S = np.eye(3)
    if np.linalg.det(U) * np.linalg.det(Vt) < 0:
        S[2, 2] = -1
    R = U @ S @ Vt
    var_s = (xs ** 2).sum() / len(src)
    s = float((D * np.diag(S)).sum() / var_s) if with_scale else 1.0
    t = mu_d - s * R @ mu_s
    T = Transform(R=R, t=t, s=s, method="stations" + ("+scale" if with_scale else ""))
    T.residuals = np.linalg.norm(T.apply(src) - dst, axis=1)
    return T


def icp_polyline(src_line: np.ndarray, dst_line: np.ndarray, iters: int = 50, with_scale: bool = False,
                 step: float = 0.5) -> Transform:
    """Geometry-only fallback: align one polyline to another. PCA init, then point-to-point ICP."""
    def densify(p):
        out = [p[0]]
        for a, b in zip(p[:-1], p[1:]):
            n = max(1, int(np.linalg.norm(b - a) / step))
            out.extend(a + (b - a) * np.linspace(0, 1, n + 1)[1:, None])
        return np.array(out)

    A, B = densify(src_line), densify(dst_line)
    # PCA initialisation: align principal axes and centroids, try both directions of the main axis
    def pca_frame(P):
        c = P.mean(0); w, v = np.linalg.eigh(np.cov((P - c).T)); return c, v[:, ::-1]
    ca, va = pca_frame(A); cb, vb = pca_frame(B)
    best = None
    for flip in (1, -1):
        va_f = va.copy(); va_f[:, 0] *= flip; va_f[:, 2] = np.cross(va_f[:, 0], va_f[:, 1])
        R0 = vb @ va_f.T
        if np.linalg.det(R0) < 0:
            R0[:, 2] *= -1
        cur = Transform(R=R0, t=cb - R0 @ ca, s=1.0, method="icp")
        treeB = cKDTree(B)
        for _ in range(iters):
            moved = cur.apply(A)
            d, idx = treeB.query(moved)
            keep = d < np.percentile(d, 90)  # trim outliers / unmatched ends
            T = umeyama(A[keep], B[idx[keep]], with_scale=with_scale)
            if np.allclose(T.t, cur.t, atol=1e-4) and np.allclose(T.R, cur.R, atol=1e-6):
                cur = T; break
            cur = T
        moved = cur.apply(A)
        d, _ = treeB.query(moved)
        cur.residuals = d
        cur.method = "icp_geometry_only"
        if best is None or cur.rms < best.rms:
            best = cur
    return best
