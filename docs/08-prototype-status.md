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

### 2026-09-18, evening: registration and principled smoothing
- **Registration module** (`src/cavemap/register.py`, `survey_io.py`): similarity transform from matched
  stations (Umeyama, optional uniform scale for phone-LiDAR scale drift) with per-station residuals, plus a
  geometry-only ICP fallback labeled as such. Survex .svx reader (normal data, units, fixes, prefixes) and
  station CSV reader. Synthetic test (`scripts/test_registration.py`): perturbed a cloud by 37 deg yaw, 2 deg
  tilt, scale 1.03, 500 m offset; 6 stations with 10 cm click noise recovered scale 0.9713 (truth 1/1.03 =
  0.9709), yaw to 0.01 deg, RMS residual 0.14 m. Centerline after registration 0.50 m mean from truth.
- **Smoothing** is no longer a magic number. The line is averaged over one local passage width (Gaussian,
  sigma = width/2, width measured per station during re-centering). Results without any per-case tuning:

| Test | Mean dist | Length error |
|------|-----------|--------------|
| Synthetic 120 m, ~5 m wide | 0.52 m | 0.0% |
| Synthetic 150 m after registration | 0.50 m | -0.2% |
| Lava tube 300 m, 10-20 m wide, vs authors' line | 1.10 m | +11.7% (partly coverage beyond their trim) |

### 2026-09-23: native import check (gate G2, first half)
Survex 1.4.22 cavern (built from source, ~/.local/bin/cavern) processed three of our exported .svx files with
0 warnings and 0 errors: lava tube (71 stations, 336.18 m, equal to our computed centerline length), synthetic
branching network (43 stations, shared junctions), and the Llewellyn entrance-room centerline (17 stations).
Survex lowercases station names by default; harmless for loading. Passage SVGs parsed as valid XML. The room-outline SVG did NOT (raw '<' in a layer label); fixed the same day with
escaping and a regression test (tests/test_outline_svg.py). Still to check: opening the SVG in Inkscape/Illustrator by a human, and Therion/Compass/Walls export.

### 2026-09-23: seven real phone scans from Ian (five caves)
Ian pushed branch ian-initial-work with GLB scans and hand-drawn maps for five caves (LFS). Extracted privately
to data/private/ian/scans (gitignored). Room outline mode runs on all seven in ~10 s each.
- Clean walls: Mulberry Mine main and extension passages, Opa's Cavern, Llewellyn entrance room.
- Fails: crawls (Llewellyn back passage; headroom below the 0.4-1.6 m wall band) and vertical pits
  (Puffball, Goon Cave bottom; need profile view, not plan).
- A headroom-relative wall band was tried and reverted: wall area swung 0.3-93 m2 across scans because the
  interior-carving step (walkable minus dilated wall cells, largest components) is unstable. Fix the interior
  definition first, then crawls. Contact sheet: data/processed/ian_contact_sheet.png (private).

### Known issues, in priority order
1. ~~Skeleton stops short of passage ends~~ Fixed 2026-09-18 with tangent-walk endpoint extension.
2. **Cross-section area unreliable on sparse clouds.** Replace grid fill with an alpha-shape polygon.
3. **Single-path only.** Branching caves come out as one trunk. Need to keep the full skeleton graph,
   name branches, and emit a Survex file with junctions.
3. **Flood fill assumes a closed shell.** Real scans have gaps (unscanned floor under water, occluded
   alcoves) that leak. Need morphological closing tuned per scan and a leak detector.
4. ~~No registration.~~ Rigid/similarity registration done 2026-09-18. Non-rigid (piecewise) drift correction not started.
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
