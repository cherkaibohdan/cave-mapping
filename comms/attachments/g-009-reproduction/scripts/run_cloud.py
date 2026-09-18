"""Run the pipeline on a real point cloud (no ground truth).

usage: .venv/bin/python scripts/run_cloud.py <cloud> <out_dir> [--voxel 0.4] [--spacing 5] [--max-points 8000000] [--name scan]
"""
import sys, time, json, argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from cavemap.io import load_points, voxel_downsample, save_points
from cavemap.centerline import extract_centerline
from cavemap.sections import cross_sections, plan_walls
from cavemap.export import stations_csv, survex, svg_plan

ap = argparse.ArgumentParser()
ap.add_argument("cloud"); ap.add_argument("out")
ap.add_argument("--voxel", type=float, default=0.4)
ap.add_argument("--spacing", type=float, default=5.0)
ap.add_argument("--downsample", type=float, default=0.1)
ap.add_argument("--max-points", type=int, default=8_000_000)
ap.add_argument("--name", default="scan")
ap.add_argument("--paths", type=int, default=1)
ap.add_argument("--smooth", type=float, default=None, help="spline smoothing; default adapts to passage width")
a = ap.parse_args()
out = Path(a.out); out.mkdir(parents=True, exist_ok=True)

t0 = time.time()
pts = load_points(a.cloud, max_points=a.max_points)
ext = pts.max(axis=0) - pts.min(axis=0)
print(f"loaded {len(pts):,} pts; extent {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} m  ({time.time()-t0:.1f}s)")
# work in a local frame to keep numbers small; remember the offset for export
offset = pts.min(axis=0)
pts = pts - offset

t1 = time.time()
ds = voxel_downsample(pts, a.downsample)
print(f"downsampled to {len(ds):,} pts at {a.downsample} m  ({time.time()-t1:.1f}s)")

t2 = time.time()
cl = extract_centerline(ds, voxel=a.voxel, station_spacing=a.spacing, n_paths=a.paths, smooth=a.smooth)
main = cl.paths[0]
L = np.linalg.norm(np.diff(main, axis=0), axis=1).sum()
print(f"centerline: {len(cl.paths)} path(s); main {len(main)} stations, {L:.1f} m; skeleton graph {cl.graph.number_of_nodes()} nodes  ({time.time()-t2:.1f}s)")

t3 = time.time()
secs = cross_sections(ds, main, slab=max(0.3, 3 * a.downsample))
left, right = plan_walls(secs)
print(f"cross-sections: {len(secs)}  ({time.time()-t3:.1f}s)")

stations_csv(out / "stations.csv", main + offset, secs)
survex(out / f"{a.name}.svx", main, secs, name=a.name)
svg_plan(out / "plan.svg", main, left, right, secs)
np.save(out / "centerline_local.npy", main); np.save(out / "offset.npy", offset)

summary = {
    "points_loaded": int(len(pts)), "extent_m": ext.round(1).tolist(),
    "centerline_length_m": round(float(L), 1), "stations": int(len(main)),
    "sections": len(secs),
    "width_m": {"min": round(min(s.width for s in secs), 2), "median": round(float(np.median([s.width for s in secs])), 2), "max": round(max(s.width for s in secs), 2)},
    "height_m": {"min": round(min(s.height for s in secs), 2), "median": round(float(np.median([s.height for s in secs])), 2), "max": round(max(s.height for s in secs), 2)},
    "area_m2_median": round(float(np.median([s.area for s in secs])), 1),
    "total_seconds": round(time.time() - t0, 1),
}
(out / "summary.json").write_text(json.dumps(summary, indent=2))
print(json.dumps(summary, indent=2))

fig, ax = plt.subplots(2, 2, figsize=(16, 11))
sub = ds[np.random.default_rng(0).choice(len(ds), min(150_000, len(ds)), replace=False)]
ax[0, 0].scatter(sub[:, 0], sub[:, 1], s=0.1, c=sub[:, 2], cmap="viridis")
ax[0, 0].plot(main[:, 0], main[:, 1], "r-", lw=1.5, label="centerline")
ax[0, 0].plot(left[:, 0], left[:, 1], "k-", lw=1); ax[0, 0].plot(right[:, 0], right[:, 1], "k-", lw=1, label="walls")
for i in range(0, len(main), 5):
    ax[0, 0].annotate(str(i), main[i, :2], fontsize=7, color="red")
ax[0, 0].set_aspect("equal"); ax[0, 0].legend(); ax[0, 0].set_title("Plan view (color = elevation)")
# skeleton graph
for u, v in cl.graph.edges:
    p, q = cl.graph.nodes[u]["xyz"], cl.graph.nodes[v]["xyz"]
    ax[0, 1].plot([p[0], q[0]], [p[1], q[1]], "b-", lw=0.5)
ax[0, 1].plot(main[:, 0], main[:, 1], "r-", lw=1.5); ax[0, 1].set_aspect("equal"); ax[0, 1].set_title("Skeleton graph (blue) and chosen path (red)")
# profile
d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(main, axis=0), axis=1))])
ax[1, 0].plot(d, main[:, 2], "r-", label="centerline z")
sd = {s.station: s for s in secs}
ax[1, 0].plot([d[i] for i in sd], [main[i, 2] + sd[i].floor for i in sd], "k-", lw=0.8, label="floor")
ax[1, 0].plot([d[i] for i in sd], [main[i, 2] + sd[i].ceiling for i in sd], "k-", lw=0.8, label="ceiling")
ax[1, 0].set_xlabel("distance along centerline (m)"); ax[1, 0].set_ylabel("z (m)"); ax[1, 0].legend(); ax[1, 0].set_title("Extended profile")
# a few cross-sections
pick = [s for s in secs if s.station % max(1, len(main) // 6) == 0][:6]
for k, s in enumerate(pick):
    ax[1, 1].scatter(s.local2d[:, 0] + k * 25, s.local2d[:, 1], s=0.5)
    ax[1, 1].text(k * 25, s.ceiling + 1, f"st {s.station}\n{s.width:.1f}w {s.height:.1f}h", ha="center", fontsize=8)
ax[1, 1].set_aspect("equal"); ax[1, 1].set_title("Sample cross-sections (looking along passage)")
fig.suptitle(f"{a.name}: {L:.0f} m centerline, {len(secs)} sections, {summary['total_seconds']} s")
fig.tight_layout(); fig.savefig(out / "overview.png", dpi=100)
print("wrote", out)
