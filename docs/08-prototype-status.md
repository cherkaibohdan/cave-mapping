# Prototype status

## 2026-09-28: current status supersedes historical readiness claims below

The mesh draft/review implementation is integrated on main. Survey parsing and anchored Cartesian
export are stricter; unsupported section areas/LRUD remain unavailable; network loops and distinct
junctions are preserved; uncertain boundaries and clearance zones stay visible. Source, geometry,
controls and artifact hashes bind each new output run. The current measured status, commands,
failure cases and matched-survey requirements are in [docs/21](21-accuracy-and-safe-use.md).

The complete automated suite passes, including native Survex serialization. All eight private mesh
robustness/stability runs completed within the declared runtime/memory limits. **All four broader
synthetic centerline accuracy cases still fail**; conservative extension loses some end coverage,
and junction clutter remains. Physical calibration, independently surveyed map accuracy, native
editor acceptance, usefulness and navigation safety are not established. The user confirmed no
matched independent measurements are currently available. The results below are historical;
statements that widths/heights are "fine" or output is ready for surveyors are not current validation.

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

### 2026-09-23, later: outline interior rebuilt from column evidence (crawls work)
`plan_outlines` no longer carves wall cells out of a walkable mask. Per 2D column it measures the first
vertical void above the floor (headroom, averaged over open columns within ~0.5 m), sets the wall height
h = min(1.0 m, headroom/2) (waist height in walking passage, mid-gap in crawls), and marks a column
interior only if it is open at h with floor below and roof above. Emptiness is counted in distinct 5 cm
height slots, so stray points do not block a column at any cell size. Interior = close 0.3 m, fill holes
(keep pillars >= 1 m2 that are mostly wall evidence), grow one cell into scanned wall cells. Floor with no
roof joins only where enclosed (entrance skylights), so ground outside an entrance is not drawn.
Pits (vertical extent > 1.4 x sqrt(plan area) and > 4 m) return no walls and stats['vertical'].
Evaluation: `scripts/eval_outlines.py` (outputs in data/processed/outline_eval, private).

| Scan | Wall m2 before | after | Spread over cell 0.08/0.10/0.12, before / after |
|------|----|----|----|
| Mulberry Main | 11.6 | 9.8 | 145% / 8% |
| Mulberry Extension | 6.6 | 6.2 | 9% / 7% |
| Opa's Cavern | 22.8 | 27.8 | 8% / 3% |
| Llewellyn entrance room | 82.9 | 184.9 | 7% / 1% |
| Llewellyn bottom (crawl) | 3.5 | 43.9 | 12% / 4% |
| Goon Cave top | 13.5 | 30.7 | 25% / 8% |
| Goon Cave bottom | 0.3 | 8.3 | 90% / 5% |
| Puffball (pit) | 5.8 | flagged vertical | 149% / n.a. |

Llewellyn entrance room grew because the old outline treated the edge of the entrance skylight as a wall;
cross-sections show the new outline sits on the real waist-height walls (evidence image in outline_eval).
Still open: Mulberry Main loses its steep climb at the far end (flagged 'steep'); Goon Cave bottom is two
chambers stepping down and is drawn in plan, but needs a profile view to check; no ground truth yet, so
"correct" means matches the cross-sections by eye, not a surveyed outline.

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
