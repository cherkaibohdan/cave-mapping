# Prototype status

## 2026-09-18: first end-to-end run on synthetic data

Built a working baseline pipeline in `src/cavemap/` and a test harness in `scripts/run_synthetic.py`.
It generates a synthetic meandering cave passage with a known centerline and known widths/heights,
runs the full pipeline, and scores the output. No real scan yet; this is the scaffold Ian's data drops into.

### Pipeline
1. Load point cloud (LAS/LAZ/PLY/PCD/XYZ) and voxel-downsample to 10 cm.
2. Voxelize at 40 cm, flood-fill from outside to turn the wall shell into a solid passage volume.
3. 3D thinning (skeletonize) to a one-voxel skeleton; build a graph; prune short spurs; take the longest path.
4. Smooth with a spline and resample to 5 m stations.
5. At each station, slice a 30 cm slab perpendicular to the centerline; measure width, height, floor,
   ceiling, and area using robust 1st/99th percentile extents.
6. Export: `stations.csv`, a Survex `.svx` file (legs as tape/compass/clino plus LRUD passage data,
   opens directly in Aven and imports into Therion), and an editable `plan.svg` with walls, centerline,
   station labels, and inset cross-sections.

### Results on a 125 m synthetic passage (408k points, 8 GB laptop)
| Metric | Value |
|--------|-------|
| Total run time | ~3 s |
| Centerline mean distance from truth | 0.31 m (0.21 m excluding extended ends) |
| Centerline 95th percentile distance | 1.0 m (driven by the open-ended synthetic tube) |
| Centerline length error | +2.1% after endpoint extension (was -5.9%) |
| Width mean relative error | 9.5% |
| Height mean relative error | 10.7% |
| Reference centerline covered within 1 m | 97% |

### 2026-09-18, later: first REAL data (public lava tube, Iceland)
Dataset: Raufarhólshellir lava tube, Zenodo 22710161, CC BY 4.0, onboard SLAM map at 10 cm, 2.4M points,
with the authors' published centerline (302 m) as reference. Run with `scripts/run_cloud.py`, voxel 0.5 m.

| Metric | First run | After re-centering + stronger smoothing |
|--------|-----------|------------------------------------------|
| Run time | 62 s | 29 s |
| Mean distance to reference centerline | 3.55 m | 1.00 m |
| 95th percentile distance | 5.5 m | 1.75 m |
| Length vs reference | +29% | +10% |

What we learned: voxel skeletons zigzag in passages 10-20 m wide. Fix was a re-centering pass (snap each
station to the midpoint of its cross-section extents) plus a stronger final spline. Remaining +10% length
is partly real: our line covers about 35 m of passage the authors trimmed. The reference is itself an
algorithm output, not ground truth, so 1 m agreement in a 10 m wide tube is near the floor of what the
comparison can show. Cross-section area is currently unreliable on sparse clouds (fill-holes fails on
10 cm sampling); widths and heights are fine.

### Known issues, in priority order
1. ~~Skeleton stops short of passage ends~~ Fixed 2026-09-18 with tangent-walk endpoint extension.
2. **Cross-section area unreliable on sparse clouds.** Replace grid fill with an alpha-shape polygon.
3. **Single-path only.** Branching caves come out as one trunk. Need to keep the full skeleton graph,
   name branches, and emit a Survex file with junctions.
3. **Flood fill assumes a closed shell.** Real scans have gaps (unscanned floor under water, occluded
   alcoves) that leak. Need morphological closing tuned per scan and a leak detector.
4. **No registration.** Real scans need to be tied to existing survey stations before comparing.
5. **Memory.** Voxel grids at 0.4 m are fine for hundreds of meters. Kilometer-scale caves need tiling.
6. **Synthetic caves are too clean.** Real cross-sections are irregular; the percentile extents will
   need to become proper outline tracing (alpha shapes) for the plan-view walls.

### Why this matters for Schatten's questions
- We can already produce the four things a surveyor cares about (centerline, dimensions, cross-sections,
  a file in their format) from a point cloud in seconds. The question is now accuracy on real data,
  which is exactly what the concierge run measures.
- The Survex export is the trust bridge: a surveyor loads our .svx next to their own and sees the
  difference immediately.

### To run
```
.venv/bin/python scripts/run_synthetic.py 120 0.4
open data/processed/synthetic/overview.png
```
