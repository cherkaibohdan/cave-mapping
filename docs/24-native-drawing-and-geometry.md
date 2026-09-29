# Native drawing and geometry verification — 2026-09-28

This iteration continues Bohdan's goal of finished survey maps. Native drawing
delivery and geometry checks are distinct requirements: a file that compiles is
not evidence that the cave has been mapped completely or accurately.

## Native drawing export

```sh
.venv/bin/python scripts/export_reviewed_map.py DRAFT_DIR REVIEW.json NEW_EXPORT_DIR --therion
```

The export keeps the bound review JSON and editable SVG, and adds `reviewed.th2`,
`therion-report.json` and `thconfig`. The export manifest hashes these five files.
Native compiler SVG hashes are recorded separately in `real-native-results.private.json`;
preview images and compiler logs are inspection aids. Unsupported native geometry or text must fail before output is created.
Running Therion on `thconfig` creates `reviewed-native.svg` for inspection.

The TH2 is an editable, unattached plan drawing in original nominal model XY units.
It uses a stationless scrap with projection `none` and explicit scale. It creates
no measured station identities or geographic north. Actual ties to adjusted survey
stations are still needed for a registered native map. See the official
[Therion scrap and drawing syntax](https://github.com/therion/therion/blob/v6.3.4/thbook/ch02.tex)
and [drawing checklist](https://therion.speleo.sk/wiki/drawingchecklist).

Wall outlines remain presumed. Outer rings and holes retain their coordinates and
explicit opposite outline roles. Detector candidates retain editable geometry and
their review attributes; they do not become confirmed geological features. Manual
rock, water, sump, flow, slope and label marks carry manual provenance. Water/sump
and rock symbol extents are schematic marks, not measured feature boundaries.
Rejected objects remain in review JSON and are omitted from drawn geometry.

Profiles and cross-sections remain in the companion SVG; the native export currently
contains the plan. Unreviewed marks must remain visibly labelled. A visible draft
notice remains even after all feature decisions are made, since these decisions do
not approve outlines, connections, clearance or navigation.

UIS flow and gradient glyph sizes are calibrated with a fixed base scale, using
the official [point symbol definitions](https://github.com/therion/therion/blob/v6.3.4/mpost/thPoint.mp)
and [MetaPost defaults](https://github.com/therion/therion/blob/v6.3.4/mpost/therion.mp).
Changing the native symbol set/base scale changes schematic glyph size. Label font
metrics differ from the SVG editor, and unsupported literal characters must be
reported explicitly rather than silently reinterpreted.

## Actual native runtime

The validation runtime was built locally from official Therion tag `v6.3.4`, commit
`17059ab27ce491f1edac150da2b7e2011f79b800`, using fmt 10.2.1 and the installed PROJ
9.9.0. The newer installed fmt 12 was incompatible with that release; the compatible
dependency was built in temporary storage. No global installation was changed.

Actual SVG map compilation uses MetaPost and pdfTeX from the portable
[TinyTeX 2026.09 release](https://github.com/rstudio/tinytex-releases/releases/tag/v2026.09),
with MetaPost and cm-super added to that temporary runtime. The downloaded archive
SHA-256 was checked against release metadata. Exact local paths, source revisions
and the binary hash are recorded in ignored `data/processed/native-therion-2026-09-28/runtime.private.json`.
Tests can opt into native rendering with `THERION_EXECUTABLE` and a suitable TeX `PATH`.

Native checks already identified a geometry error that text-only tests missed:
Therion's `-close on` replaces the final vertex with the first, so exported closed
rings must repeat their first vertex explicitly. Merely setting a closure flag
would lose a corner. This must be checked on rendered output and native geometry.

## Geometry findings

An attempted seeded slice-fill method improved one synthetic case's metrics but
was rejected after independent adversarial review: a small sampling gap could
cause it to classify a central rock pillar as passage. It is not part of the
delivered reconstruction algorithm.

The existing morphological closing also joined two nearby, separate tube shells.
Closing must preserve observed components and have bounded work on fragmented
clouds. Even that constraint cannot establish topology within a single connected
shell: a narrow gap between the arms of a U-shaped passage remains an explicit
known failure. No claim of validated connectivity follows from volume containment.

The centerline work instead constrains smoothing and station resampling against
the reconstructed support. Extra bend stations are preferable to cutting a chord
across missing volume. This only checks the inferred volume; independent station,
wall and connection measurements remain necessary. Frozen benchmark targets must
remain unchanged and failures must be reported alongside improvements.

## Frozen synthetic replay

The same four inputs, evaluator and thresholds were replayed against `3ba87b7`.
All four still fail the combined accuracy gate. Unsupported final chords decrease
from 14 total to zero, but missing ends and contact with observed surface voxels
remain. Mean distance is worse in all four final cases: the previous smoothing
cut unsupported corners, and the revised curve retains those supported bends.
This is a containment/correctness improvement, not a measured accuracy gain.

| Length / seed | Symmetric mean / p95 (m) | Reference coverage within 1 m | Length error | Surface-contact legs | Gate |
|---|---:|---:|---:|---:|---|
| 60 / 0 | 0.855 / 2.514 | 70.28% | +1.49% | 14 | Fail |
| 120 / 1 | 0.557 / 0.882 | 92.93% | -6.42% | 10 | Fail |
| 120 / 7 | 0.539 / 0.977 | 93.11% | -5.27% | 9 | Fail |
| 150 / 3 | 0.953 / 2.000 | 68.19% | +0.24% | 18 | Fail |

A first constrained implementation introduced backward travel during recentering.
That defect was fixed before this replay by resampling the coarse curve to supported
nominal intervals before estimating cross-section tangents. The earlier candidate
results are retained as `benchmark-before-coarse-fix.json` and are not release evidence.

The reference follows the synthetic generator's specified axis; flattened floors
make it differ from some geometric definitions of a section centre. This observation
does not change the frozen reference or excuse the missed coverage. Future benchmark
interpretation should declare the intended centreline definition explicitly.

Reproduction: `scripts/benchmark_accuracy.py --baseline-ref 3ba87b7 --out NEW_REPORT.json`.
The recorded output and exact source fingerprints are in ignored
`data/processed/centerline-geometry-2026-09-28/benchmark.json`.

## Current native evidence and remaining work

All eight real scan drawings were exported without accepting any candidate or adding
manual observations. Every file compiled successfully through Therion 6.3.4. The native
wall/extent distinction remains intact, including the vertical scan with no inferred
plan walls. The private gallery is `data/processed/native-therion-2026-09-28/index.html`.
All eight previews were rendered and visually checked. Preview rasterization resolves
SVG inherited paint values in memory to work around MuPDF's handling of `fill=inherit`;
the native SVG files remain unchanged. Dense unreviewed labels still overlap, and native
SVG text depends on available fonts. This is an editable native handoff, not finished
cartographic layout.

Native compiler tests and independent probes check wall corners and holes, nested
outlines, large coordinate offsets, cardinal arrow directions, literal supported labels, distinct
water/sump patterns, visible review labels and adversarial generated-ID collisions.
Native labels currently reject non-ASCII and some ordinary punctuation when default
fonts cannot preserve their literal rendering. Full Unicode/punctuation support,
station-linked scraps, native profile/section export and final label layout remain
necessary work.

The connected-hairpin closing failure remains a strict expected-failure test, not a
passing topology result. Additional tests verify separate close passages, stacked
passages and rock pillars. Network smoothing has not yet adopted the new trunk helper;
branch and loop preservation need their own replay. Independent field measurement
and surveyor acceptance requirements in docs/21 remain unmet.

## Release checks

Final verification: **586 tests pass, one strict expected failure** for the known
connected-hairpin shortcut. This includes actual native compilation, and the
required `scripts/run_synthetic.py 120 0.4` replay completed. Final exporter guards
reproduced byte-identical TH2/configuration files and equal sidecar reports for all
eight already compiled drawings; the original generation manifests are retained.
This recheck is recorded separately in `final-reverification.private.json`.
Unknown drawing layers now fail explicitly, including transform formatting variants,
instead of disappearing from the native export.
