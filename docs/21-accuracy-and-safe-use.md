# Accuracy and use status — 2026-09-28

Bohdan requested continued implementation for both surveyor-reviewed drafting and navigation/route planning. He confirmed that no matched independent survey measurements are available yet. This authorizes engineering work; it does not establish field accuracy.

**Current result: experimental editable drafts with stronger measurement safeguards. Navigation remains unvalidated.** The software does not have a navigation approval mode. Passing control-point tolerances, accepting every candidate in the reviewer, or successfully compiling a Survex file does not change that status.

## What changed

The committed mesh implementation from `codex/mesh-draft` is now integrated on `main`, retaining the later main-branch parser and outline fixes. It produces an editable SVG, actual mesh sections, a projected profile, candidate geometry, an offline review page and a run manifest. Source scans and detailed output remain in ignored local directories.

- Survey input now rejects malformed or unsupported geometry-changing readings instead of silently accepting them. Origin fixes, station case, units, CSV fields, duplicate coordinates and incompatible loop/fix constraints are checked. This restricted reader does **not** adjust survey loops; import already adjusted station CSV coordinates when needed.
- Survex export preserves the supplied absolute origin and precise Cartesian leg deltas. Generated station IDs remain explicitly distinct from measured station identities. Native passage tubes stop across missing section measurements. Unknown or negative LRUD is omitted.
- Point-cloud section area is available only for a sufficiently sampled, simple radial boundary. Open arcs, sparse rings, competing surfaces and missing evidence produce `null` in data and blank CSV area cells. Dimensions are observed percentile extents, **not minimum traversable clearance**. Mesh sections independently retain open boundaries without assigning a closed area.
- Network evaluation measures the union of actual branch segments in both directions. It cannot invent connecting legs between separate branches. Omitted geometry now increases reference-to-estimate error.
- Networks preserve pure loops and distinct junctions instead of merging nearby junctions by proximity. Disconnected skeletons reject explicitly. If smoothed branch legs leave supported volume, only a checked original skeleton route can replace them; otherwise extraction fails.
- Point-cloud extraction limits dense grids, skeletons and resampling. Endpoint extensions and recentering cannot jump through unsupported volume. The real-data command refuses to export a smoothed trunk that crosses unsupported cells. These are checks against reconstructed geometry, not proof of real passage clearance.
- LAS/LAZ loading streams chunks; NPY uses memory mapping; mesh sampling is bounded before allocating samples. Other point readers reject files above 256 MiB before loading. Very large or compressed non-streamed formats remain outside the verified small-scan envelope.
- Mesh raster support checks intermediate surfaces at each sampled raster location. Hidden overhangs no longer allow a floor/roof pair to imply an unobstructed column. Boundaries inferred from coverage are dashed; low-clearance and unresolved-roof overlays are retained in the reviewer.
- Closely spaced paired surfaces are distinguished from a missing roof using local surface evidence. The very-low-clearance layer is an estimate requiring review; it is not an entry/clearance approval.
- Each real-data run requires a new output directory. Artifacts are bound by hashes, including loaded mesh geometry (external glTF buffers matter), control input and actual Python source files. `validate_draft.py` detects missing, changed or mixed artifacts. Hashes establish consistency, not geometric truth or authenticity.

Survex syntax and native behavior are checked against its [official data-file manual](https://survex.com/docs/manual/datafile.htm). Local analytic, adversarial and native tests are in `tests/`; no private scans are test fixtures in Git.

## Running the reviewed draft workflow

Use the existing Python 3.10 environment. `requirements.txt` records the installed direct versions used for these checks; a clean-machine installation has not yet been independently verified. Native `cavern` and `dump3d` are optional test dependencies and need their standard Survex runtime files.

```sh
.venv/bin/python -m pytest -q
.venv/bin/python scripts/run_mesh_draft.py /path/to/private-scan.glb data/processed/run-001
.venv/bin/python scripts/validate_draft.py data/processed/run-001
```

Open `data/processed/run-001/review.html` locally. Inspect plan, profile, sections and all missing/uncertain areas. Accepting/rejecting a candidate is only a cartographic decision; it does not approve the rest of the map. Download review JSON to keep decisions, and save the reviewed SVG for editing. A subsequent computation must use another directory, such as `run-002`; the reviewer rejects decision files bound to a different draft.

`--unit-scale` explicitly converts source units. GLB/glTF default to Y-up→Z-up; other formats retain input axes unless `--up-axis` is supplied. `--scale-confirmed` is an **operator declaration** that physical scale was checked; it is not a measurement or software verification.

```sh
.venv/bin/python scripts/run_cloud.py /path/to/private-cloud.las data/processed/trunk-001 --name draft
.venv/bin/python scripts/validate_draft.py data/processed/run-001 --require-navigation
```

The point-cloud command exports a **single inferred trunk**, its station CSV, Survex file, SVG and diagnostic summary. It does not represent a complete route network. `--require-navigation` always exits nonzero in this version, even for an intact draft whose check points meet a declared tolerance.

## Supplying actual station controls

Both real-data commands accept `--controls /path/to/controls.json`. Use schema `terra-controls-1` with these fields:

| Field | Required meaning |
|---|---|
| `coordinate_convention` | Exact string `z-up-after-unit-scale`; scan control coordinates are after axis conversion and the supplied unit multiplier, before registration/local translation |
| `target_coordinate_convention` | Exact string `z-up-metres` |
| `target_frame` | Description of the actual survey frame and datum |
| `controls` | Rows containing unique `id`, role `fit` or `check`, and finite three-element `scan`/`survey` coordinate arrays |
| `validation` | Optional predeclared policy described below; without it the control status is unvalidated |

At least three distinct non-collinear fit controls are needed. Check controls must be separate measurements and cannot reuse fit coordinates. Fit uses only `fit` rows. `--fit-scale` optionally estimates uniform scale, never non-rigid drift. Bad check points are not discarded or used to improve the fit.

The optional `validation` object requires **all** of `max_fit_error_m`, `max_check_error_m`, `min_check_count` (at least 3), `independent_measurements` (boolean), and `reference_provenance` (measurement source/date/uncertainty). A surveyor must select tolerances before seeing the residuals and assess the reference uncertainty; this code does not propagate a full uncertainty model. Nearly collinear check configurations remain unvalidated. Excess fit or check error blocks draft generation. Insufficient independent evidence remains unvalidated; a numerical pass is called `checks_within_tolerance` and applies only at those points.

## Evidence from this implementation

**Later 2026-09-28 update:** constrained smoothing/resampling and component-preserving
closing remove unsupported final chords in the four-case replay, but all accuracy
gates still fail. The historical numbers below describe the earlier implementation.
Current measurements, remaining surface contacts and a known connected-hairpin
closure defect are recorded in docs/24-native-drawing-and-geometry.md.

`scripts/benchmark_accuracy.py --baseline-ref 1375355` compares four declared synthetic single passages using the same new evaluator for both old and new code. The suite uses 400,000 sampled surface points per cave plus generator rubble, 0.1 m downsampling, 0.4 m extraction voxels and 5 m nominal station spacing. Geometry targets remain mean ≤0.5 m, p95 ≤1 m, reference coverage ≥95% within 1 m and absolute length error ≤3%; unsupported final smoothed legs also fail.

| Length parameter / seed | Symmetric mean / p95 (m) | Reference coverage within 1 m | Length error | Accuracy gate |
|---|---|---|---|---|
| 60 m / 0 | 0.709 / 1.843 | 69.34% | +0.25% | Fail |
| 120 m / 1 | 0.530 / 0.810 | 92.80% | −6.45% | Fail |
| 120 m / 7 | 0.538 / 1.075 | 92.50% | −5.45% | Fail |
| 150 m / 3 | 0.897 / 1.939 | 68.62% | −0.27% | Fail |

The baseline also fails the full set of targets in all four cases. The conservative change is **not a uniform accuracy improvement**: it prevents unsupported extrapolation but worsens end coverage and some distances. In seed 1, estimate-to-reference p95 improves from 1.458 m to 0.790 m, while length becomes 6.45% short and maximum reference-to-estimate error is 7.79 m. Reporting only the better p95 would hide missing passage.

The branching replay retains 23 branches and 13 skeleton junctions, with 87% main-passage coverage and 92% side-passage coverage. This exposes excess skeleton junction detail and missed passage; it does not pass practical map accuracy goals.

Eight private meshes completed the draft/stability benchmark. All met the existing 60-second/2-GiB per-process targets; applicable plan areas varied under 20% over 0.08/0.10/0.12 m cells, and the vertical case retained its view classification. These results establish bounded execution and sensitivity to cell size, **not correct outlines**. Several mesh sections remain open/uncertain, correctly withholding area.

Native Survex tests compile exports and inspect coordinates/LRUD using `cavern`/`dump3d` 1.4.22, including inclusion under inherited units/calibration/case settings. These validate serialization within native centimetre storage precision. A new browser visual check was unavailable because the browser tool blocks local-file URLs; offline review logic and SVG structure were exercised by the automated tests. Human editor acceptance remains open.

## Work still required before field reliance

1. Ian: provide one scan with independent survey station/check measurements, physical unit/up-axis confirmation, measured coverage, reference provenance, uncertainty and permission to use it privately. Distribute checks across the mapped extent, elevations, junctions and ends; a cluster near the entrance cannot validate the whole cave.
2. Engineering: recover endpoints without crossing unknown geometry, control centerline smoothing and junction clutter, measure omitted branches, and replace inferred plan boundaries with explicit observed/unknown boundary evidence. Replay the fixed benchmark scope; do not relax targets to hide failures.
3. Ian/surveyor: agree use-specific error and completeness criteria before running the matched case. Independently check distances, vertical relations, connections, omitted passage and clearance features throughout the proposed use area. Neither a same-scan hand map nor registration fit error supplies that evidence.
4. Surveyor: finish an editable draft in the native workflow, inspect all uncertainty, record corrections and acceptance, then measure the full job time. Navigation needs a separate explicit acceptance decision with adequate current field evidence; it remains blocked in the software's validation status.
