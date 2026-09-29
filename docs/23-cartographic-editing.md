# Cartographic editing milestone — 2026-09-28

Bohdan directed continued engineering toward finished survey maps ready for use.
The milestone adds an editable symbol workflow and recovers limited rough-floor
evidence. It does not complete automatic map generation or establish field accuracy.
The acceptance gaps in docs/21 remain in force. No matched independent measurements
are currently available.

## Implemented workflow

Each generated `review.html` is an offline editor for its exact source draft. Users
can add rock, water, sump, flow, slope and text marks; move, rotate, resize, accept,
reject or delete them; and undo/redo changes. Marks use original plan coordinates.
Profile and section views cannot receive plan annotations. Saved JSON records manual
provenance and decisions separately from detector output, with four source/configuration
hashes to prevent attaching a review to the wrong map.

The editable SVG export keeps original walls, profile, sections and transforms.
Rejected features are removed from drawn geometry but retained in review metadata.
Unreviewed marks remain visibly distinct from accepted marks. Expanding the sheet
for edge annotations preserves the original physical scale. All candidate decisions
being complete does not approve walls, connectivity, clearance or navigation.

The symbols are simplified project glyphs, not a certified UIS/NSS symbol set.
Semantic references are the [Therion drawing reference](https://therion.speleo.sk/wiki/tbe:wiki2)
and [drawing checklist](https://therion.speleo.sk/wiki/drawingchecklist).
Direction is explicit: model +X at zero degrees, positive rotation counterclockwise.
Text is literal and does not become executable SVG or HTML. The shared symbol library
keeps the Python export, interactive editor and printed legend consistent.

```sh
.venv/bin/python scripts/run_mesh_draft.py PRIVATE_SCAN.glb NEW_DRAFT_DIR
# Open NEW_DRAFT_DIR/review.html, edit and save the review JSON.
.venv/bin/python scripts/export_reviewed_map.py NEW_DRAFT_DIR REVIEW.json NEW_EXPORT_DIR
```

The CLI rejects mixed artifacts, stale reviews and known failed control checks before
creating output. It saves the normalized review embedded in the SVG, recomputes the
decision-completion flag, and writes hashes of the exported artifacts. Legacy
`terra-review-1` files load with no manual marks. A later 2026-09-28 iteration adds optional native Therion plan export via `--therion`;
see docs/24 for actual compiler checks and remaining limitations. Registered native
survey scraps and native profile/section export remain unfinished.

## Detector change and evidence

The previous strict floor classification dropped some steep facets on rough protrusions.
A separate candidate-support pass can recover lower-surface evidence only with exactly
two observed vertical layers, a separately classified ceiling, connected floor anchors
and a bounded distance to those anchors. Near-vertical facets remain excluded. This
support is used only for potential symbols; measurement floor/ceiling rasters are unchanged.
Open edge plateaus are suppressed as block candidates. Polygon seams are invariant to
triangle winding within the declared rounding tolerance.

At unchanged settings, one private rough scan gained candidate support from 4.6464 to
5.0816 nominal square metres and went from zero to one protrusion candidate. Measurement
rasters were identical. This is a modest evidence-recovery improvement, not demonstrated
real-map symbol accuracy: exploratory reference-cell recall remained zero. Material
identity, occlusion and triangle-centroid sampling remain unresolved limitations.

## Validation and remaining work

The complete suite passes **513 tests**, including native Survex serialization checks.
All eight private scans were regenerated with matching current source fingerprints;
the original wall, observed-extent, profile, section and clearance layers are identical.
Candidate counts increased from 50 to 61, without ground-truth validation of those marks.
All eight sheet previews were rendered and visually inspected. The refreshed gallery is
`data/processed/five-cave-cartography-2026-09-28/index.html`; every scan links to its
new editor. It reproduces both third-map placement scores and retains all other footprint
scores. Integrity and geometry comparisons are recorded under
`data/processed/cartography-2026-09-28/`.


Focused tests cover rough slopes, roof-only scans, partial overhangs, stacked surfaces,
steps, disconnected geometry, winding, resource limits, annotation validation, source
binding, export scale and geometry preservation. Production JavaScript is exercised in
an offline DOM through add/move/rotate/undo/redo/save/load/export. SVG layout methods are
mocked there, so a real browser/native-editor usability trial remains necessary.

The synthetic 120 m run still has 92.8% reference coverage within 1 m, 0.53 m symmetric
mean distance and 7.79 m maximum error. Broader four-case accuracy targets remain unmet.
No independent field accuracy, safe navigation or completed survey map is claimed.

Next priorities are measured feature truth, better endpoint/branch geometry without
inventing passage, station-linked native cartographic export, multi-level/scan assembly
with verified ties, and a timed surveyor editing/acceptance trial. Dense candidate sets
also need local bounding-box suppression updates instead of per-polygon full-raster work. Manual editing supports
corrections while automatic reconstruction continues to improve; it is not a substitute
for the requested automatic finished-map goal.
