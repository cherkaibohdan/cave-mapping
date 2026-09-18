"""Point cloud loading. Everything becomes an (N, 3) float64 numpy array in meters."""
from __future__ import annotations

from pathlib import Path

import numpy as np


def load_points(path: str | Path, max_points: int | None = None) -> np.ndarray:
    """Load .las/.laz/.ply/.pcd/.xyz/.csv/.npy into an (N,3) array.

    max_points: if set, randomly subsample to at most this many points (memory guard;
    this Mac has 8 GB RAM, so keep working sets under ~20M points).
    """
    path = Path(path)
    suf = path.suffix.lower()
    if suf in (".las", ".laz"):
        import laspy

        with laspy.open(path) as f:
            las = f.read()
        pts = np.column_stack([las.x, las.y, las.z]).astype(np.float64)
    elif suf in (".ply", ".pcd", ".xyz", ".pts"):
        import open3d as o3d

        pcd = o3d.io.read_point_cloud(str(path))
        pts = np.asarray(pcd.points, dtype=np.float64)
    elif suf == ".npy":
        pts = np.load(path).astype(np.float64)
    elif suf in (".csv", ".txt"):
        pts = np.loadtxt(path, delimiter=",", usecols=(0, 1, 2)).astype(np.float64)
    else:
        raise ValueError(f"unsupported point cloud format: {suf}")

    if max_points is not None and len(pts) > max_points:
        idx = np.random.default_rng(0).choice(len(pts), max_points, replace=False)
        pts = pts[idx]
    return pts


def save_points(path: str | Path, pts: np.ndarray) -> None:
    path = Path(path)
    suf = path.suffix.lower()
    if suf == ".ply":
        import open3d as o3d

        pcd = o3d.geometry.PointCloud()
        pcd.points = o3d.utility.Vector3dVector(pts)
        o3d.io.write_point_cloud(str(path), pcd)
    elif suf == ".las":
        import laspy

        header = laspy.LasHeader(point_format=0, version="1.2")
        header.offsets = pts.min(axis=0)
        header.scales = np.array([0.001, 0.001, 0.001])
        las = laspy.LasData(header)
        las.x, las.y, las.z = pts[:, 0], pts[:, 1], pts[:, 2]
        las.write(str(path))
    elif suf == ".npy":
        np.save(path, pts)
    else:
        raise ValueError(f"unsupported output format: {suf}")


def voxel_downsample(pts: np.ndarray, voxel: float) -> np.ndarray:
    """Keep one averaged point per voxel. Pure numpy, no Open3D dependency."""
    keys = np.floor(pts / voxel).astype(np.int64)
    _, inv, counts = np.unique(keys, axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    sums = np.zeros((len(counts), 3))
    np.add.at(sums, inv, pts)
    return sums / counts[:, None]
