# Native sections and network geometry — 2026-09-28

This continues the finished-survey-map mandate. The native workflow now carries more
of the existing measured mesh geometry, while branch/loop smoothing receives the
same support constraints as the trunk. Independent field accuracy remains unknown.

## Native profile and cross-sections

The reviewed-map command's `--therion` option supplies the original `sections.json`
to the exporter. Its exact text must match the source manifest hash. The exporter
also checks the drawn curves, open/closed flags, coordinate frames and plan cut
locations against that document; mixed or malformed data rejects before output.

Profile and section geometry is represented by separate editable Therion scraps,
embedded below the plan with native `point section` references. Their local UV
coordinates retain nominal metric scale; sheet placement is a layout choice, not
a measured station tie. The report records each slice's origin, normal and axes,
the profile heading and projection axes, and the link between S1… labels and plan
cuts. Open boundaries remain open. The profile is a projected silhouette, not a
longitudinal survey traverse or a passage connection claim.

Native syntax follows the official [Therion drawing reference](https://github.com/therion/therion/blob/v6.3.4/thbook/ch02.tex).
The temporary compiler and dependency provenance are recorded in docs/24. Compile
success establishes format and rendering behavior, not survey accuracy. Draft and
unreviewed labels remain visible, and every original candidate decision is retained.

## Network smoothing

Previously an unsupported smoothing result could force an entire branch back to
its dense voxel skeleton. Each correction and resampling stage now preserves
supported adjacent legs, retains additional bend stations and keeps shared junction
coordinates fixed. Pure loops retain their anchor and closing edge. The requested
station interval does not remove the local tangent samples needed for recentering:
coarse spacing is capped at four voxels before final requested-interval resampling.
Observed-surface contacts are reported separately from reconstructed-volume support.

Independent analytic tests exercise a narrow hairpin, a closed loop and a T-junction
at requested station spacings of 5 m and 50 m. These tests supply known corridor
volumes and skeletons to isolate the smoothing stage, then densely sample the final
legs and verify connectivity, shared coordinates, closing edges, length retention
and fewer station vertices. They do not validate cloud-to-volume reconstruction.

`scripts/benchmark_network.py --baseline-ref b812516 --out NEW_REPORT.json` replays
the same four single-passage inputs and unchanged accuracy thresholds as the trunk
benchmark, applying them to all returned branches. Both baseline modules are loaded
from the specified Git revision. The report records serialized station graph cycle
rank and consistency as well as geometric accuracy. Preserving skeleton topology
does not prove that the inferred skeleton matches real passage topology.

## Frozen results and checkpoint maps

Checkpoint `e2e358d` was rerun on all eight original private scans with the prior
configuration for each scan. All eight draft-integrity checks and actual native
compilations pass, and every run records the same checkpoint module hashes. Each
native sheet contains its profile and all sections (three per scan). The private gallery is `data/processed/checkpoint-2026-09-28/index.html`.
The preview overview and per-scan SVG/PNG/TH2 files are beside it; raw inputs remain
private. No candidates were accepted and no manual annotations were added.

**All eight automatic mesh SVGs are byte-identical to the previous run.** This
checkpoint changes native delivery and the point-cloud network pipeline, not mesh
outline or candidate detection. It must not be advertised as improved automatic
symbol recognition or new real-scan accuracy. Native unreviewed labels still overlap
in crowded areas; label layout and geographic station ties remain unfinished.

Final network replay against `b812516`:

| Case | Symmetric mean: previous → current (m) | Current p95 (m) | Coverage within 1 m (%) | Length error (%) | Gate |
|---|---:|---:|---:|---:|---|
| 60 / 0 | 0.872 → 0.850 | 2.304 | 71.49 | +37.32 | Fail |
| 120 / 1 | 0.540 → 0.500 | 0.824 | 95.65 | +6.95 | Fail |
| 120 / 7 | 0.523 → 0.482 | 0.901 | 94.38 | +1.32 | Fail |
| 150 / 3 | 1.258 → 1.215 | 2.803 | 67.19 | +48.51 | Fail |
| Composite main + side | 0.572 → 0.626 | 2.096 | 86.62 | +28.51 | Fail |

The exact mean for 120/1 is 0.500491 m, above the 0.5 m target despite rounding.
All four single-passage means improve, but coverage worsens in two. The composite
branch fixture worsens in mean, coverage and length error; its previous coverage
was 89.00% and length error +23.38%. This is not a uniform accuracy gain. All
serialized station graphs preserve the extracted skeleton's cycle rank, including
spurious-looking small cycles; this does not validate real passage topology.
Exact results and code fingerprints are in `data/processed/network-geometry-2026-09-28/benchmark-final.json`.

The full suite passed **616 tests with 11 strict expected-failure cases**. A final
width-position binding correction was independently rerun through all 26 network
tests. The required synthetic replay and existing composite-branch script both ran.
The latter retains 23 branches/13 junctions, with rounded main/side coverage 84%/91%.

## Reconstruction experiments rejected

Production `centerline.py` is unchanged in this checkpoint. Removing wall voxels
from inferred volume fixed some hairpins but reduced two tested reference coverages
from 70.3% to 19.8% and from 92.9% to 33.0%. Other local-closing proposals invented
space within thin pillars, enclosed rock or bulging rock columns. None was adopted.
The local experiment report, exact results and reproduction scripts are in ignored
`data/processed/volume-inference-2026-09-28/`.

The 11 expected failures document observed current-code cases: original/rotated
hairpins, narrow pillars, repaired inner-wall gaps, a bulging column and nested rock.
Passing cases still require useful small-hole repair, correct open ends, and wider
pillars/separate passages. More tests expose the limits; they do not fix them.
Reliable inference of passage, rock and unknown space remains essential to finished
survey maps, alongside independently measured field controls and surveyor review.

Preview verification found that PyMuPDF ignored SVG dash patterns. All checkpoint
PNGs were regenerated with the bundled Sharp/librsvg renderer after an independent
dashed-line fixture passed; source SVG files are unchanged.
