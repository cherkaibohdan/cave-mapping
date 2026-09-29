# Registered maps and voxel topology — 2026-09-28

This checkpoint continues the finished-survey-map goal. It corrects two geometric
operations and prepares native drawings to retain supplied survey station ties.
Independent field accuracy remains unknown; Bohdan confirmed there are no matched
measurements yet. The frozen synthetic accuracy gates still fail.

## Explicit native station ties

The reviewed-map exporter optionally accepts the original registration controls,
an adjusted station CSV, and an explicit control-to-station binding document.
It produces editable native plan and projected-profile geometry in that supplied
survey frame. It does not infer measured survey legs or adjust a traverse.
Format semantics follow the official
[Therion 6.3.4 drawing reference](https://github.com/therion/therion/blob/v6.3.4/thbook/ch02.tex).

The mesh was already axis-converted, unit-scaled, registered and localized during
draft generation. Applying that registration again would distort it. Native
anchors therefore use the **adjusted target survey positions**, translated into
the existing local drawing frame. They are survey references, not a claim that a
scan-picked point was measured at that exact drawing position. Observed scan
positions and residuals remain separate evidence in the report.

Only fit stations anchor the native scraps. Held-out check stations are displayed
without entering the native scrap transformation; their residuals remain visible
in the evidence report. A failed predeclared fit/check tolerance still withholds
export. Missing independent evidence retains unvalidated status. No geographic
north is inferred, and the native north arrow is suppressed.

The registration and localization digest is included in the draft configuration
before the review is generated. Export requires the original controls, recomputes
their fit, checks axes/units/transform order, and rejects mismatched station targets
or changed frames. Older registered drafts without this review-bound frame must
be regenerated and reviewed. Cross-machine numerical differences can conservatively
require regeneration as well; the original registration report is compared exactly.
This is accidental-change detection, not a digital signature of field measurements.

The supplied station CSV uses `name,x,y,z` in survey metres. The JSON binding document
requires schema `terra-station-bindings-1`, the same `target_frame` as the controls,
`reference_provenance` describing source/date/uncertainty, and a `bindings` array.
Each row has exactly `control_id` and `station_name`; every original fit and check
control must appear once. Station identities are explicit, distinct CSV names.
Use the control conventions and predeclared tolerance policy in docs/21.

Generate the registered draft with `scripts/run_mesh_draft.py --controls`, preserving
the real source units and up-axis. Save decisions from its offline review, then:

```sh
.venv/bin/python scripts/export_reviewed_map.py DRAFT_DIR REVIEW.json NEW_OUTPUT_DIR \
  --therion --controls ORIGINAL_CONTROLS.json \
  --station-csv ADJUSTED_STATIONS.csv --station-bindings STATION_BINDINGS.json
```

The package includes `reviewed.th2`, `registered-survey.th`, a registered profile
when available, `thconfig`, the original three input files, and reports binding
their exact hashes. `fix` records in the native coordinate snapshot preserve
already adjusted coordinates; they do not assert zero measurement uncertainty.
Cross-sections retain their editable local UV geometry and report their survey
origins. Their sheet placements remain layout choices. Existing unregistered
exports remain supported.

Actual Therion 6.3.4 checks exercise Y-up input in feet, unit scaling, three-axis
rotation, fitted uniform scale and large synthetic survey coordinates. The
compiled plan and profile vertices agree with the source geometry relative to
displayed stations within 1 mm of native serialization rounding. The comparison
uses the fixed 1:100 scale and allows only page translation; it cannot fit away
a rotation or scale error. Changing one held-out target by `(4, −3, +7)` metres
leaves both plan and profile geometry unchanged in that common station frame.
Native XVI station deltas separately verify plan and elevation projection.

The initial prototype showed why this matters: anchors at the transformed scan
marks produced 0.59822% maximum native distortion even though the fit residual
was only 0.012886 m. Target-coordinate anchors preserve the already registered
drawing. These are synthetic serialization results, not field error bounds.
Reproduction and persistent synthetic examples are in
`data/processed/station-ties-2026-09-28/HANDOFF.md`.

## Recentring on sloping passages

The XYZ bounding-box midpoint of a skew cross-section does not necessarily lie in
the cross-section plane. Applying it directly could move a station along the passage
while attempting a lateral correction. `recenter` now projects that proposed movement
back into the plane perpendicular to the station tangent.

An analytic triangular section previously moved stations 0.866025 m along the
passage; the corrected longitudinal movement is below 2e-12 m. Tests rotate the
section and also require a real lateral correction to be recovered, so disabling
recentering would not pass. This is a correctness fix, not a claim that every
reconstructed centerline becomes more accurate.

## Redundant voxel connections

Full 26-neighbor adjacency creates triangular graph loops at simple voxel bends
and extra junctions. The graph builder now removes an edge only when an alternate
route remains entirely within one 2×2×2 voxel cell. It preserves every node and its
coordinates and never adds an edge or joins nearby passages. All occupied unit
cubes within that cell share a corner; this local replacement cannot surround a
resolved voxel hole. Longer and genuine small voxel loops remain represented.

Independent cubical-cell counts verify all 255 nonempty 2×2×2 masks, all 511 planar
3×3 masks, 144 axis symmetries and 512 seeded 3D masks. No audited configuration
lost a resolved voxel loop or changed its component count. **123 of the 512 dense
3D cases retain extra graph cycles:** this is a conservative local reduction, not
a complete reconstruction of voxel topology or a validation of physical passages.

Diagnostics distinguish removed redundant-edge length from deliberately pruned
spur length. Local searches inspect at most eight nodes in each candidate cell;
there is no whole-graph path search or pairwise distance matrix. A 250,000-node
straight-graph audit used 303.7 MiB peak process memory and 6.88 seconds on this
machine. That is a measured case, not a worst-case dense-graph resource bound.

## Frozen geometric results

Both changes are compared with the previous checkpoint `72e505d`, using the same
inputs and thresholds. The complete gates require symmetric mean ≤0.5 m, p95
≤1 m, reference coverage ≥95%, absolute length error ≤3%, and the existing support
or topology checks. No threshold was relaxed.

Network extraction, including all returned branches:

| Length / seed | Mean: previous → current (m) | Current p95 (m) | Current coverage (%) | Current length error (%) | Gate |
|---|---:|---:|---:|---:|---|
| 60 / 0 | 0.850 → 0.852 | 2.315 | 71.22 | +34.87 | Fail |
| 120 / 1 | 0.500 → 0.502 | 0.821 | 95.65 | +2.58 | Fail |
| 120 / 7 | 0.482 → 0.484 | 0.903 | 94.38 | +1.44 | Fail |
| 150 / 3 | 1.215 → 1.211 | 2.789 | 67.14 | +48.36 | Fail |
| Composite main + side | 0.626 → 0.617 | 2.097 | 87.53 | +26.30 | Fail |

The composite graph changes from 23 branches / 13 junctions / 4 graph cycles to
11 / 5 / 0. Its independently counted voxel topology has no loops, so the removed
cycles were graph-representation artifacts. Excess branches and reconstructed
length remain. The retained loop in case 120/1 exists in the inferred voxel set;
that does not establish a physical cave loop. Three network mean errors worsen
slightly versus the previous checkpoint; this is not a uniform accuracy gain.

Trunk-only extraction:

| Length / seed | Mean: previous → current (m) | Current p95 (m) | Current coverage (%) | Current length error (%) | Gate |
|---|---:|---:|---:|---:|---|
| 60 / 0 | 0.855 → 0.855 | 2.514 | 70.28 | +1.48 | Fail |
| 120 / 1 | 0.557 → 0.555 | 0.878 | 92.86 | −6.43 | Fail |
| 120 / 7 | 0.539 → 0.535 | 0.977 | 93.11 | −5.27 | Fail |
| 150 / 3 | 0.953 → 0.954 | 2.002 | 68.19 | +0.23 | Fail |

Exact final reports are `network-final.json` and `trunk-final.json` in
`data/processed/registered-topology-2026-09-28/`.
The adjacency-only audit, whose before/after snapshots share the same recenter
implementation, is in `data/processed/network-topology-2026-09-28b/`. Its composite
mean changes from 0.677 to 0.617 m; it must not be confused with the combined
comparison against `72e505d` above.

Reproduce the combined comparisons from the repository root:

```sh
.venv/bin/python scripts/benchmark_accuracy.py --baseline-ref 72e505d --out NEW_TRUNK_REPORT.json
.venv/bin/python scripts/benchmark_network.py --baseline-ref 72e505d --out NEW_NETWORK_REPORT.json
.venv/bin/python scripts/run_synthetic.py 120 0.4
```

Both benchmark commands intentionally return exit code 1 when accuracy gates fail.
The required synthetic replay completed and exports its current geometry and
separate surface-contact, omitted-route and adjacency diagnostics.

## Reconstruction remains unresolved

Volume candidates remain experimental. Passing the existing 21 volume fixtures
was insufficient: an independent fully sampled chamber with an internal rock
block, inner room and real connecting neck exposed false deletion of the neck by
ray-parity filtering. Missing samples and tangential wall crossings can make
inside/outside votes ambiguous. No volume candidate from this session is adopted.
Four rotated nested-room regression cases now require preservation of every
known air voxel and connectivity restricted to that true-air region, so a false
rock shortcut cannot hide a severed connection. Production passes all four; the
rejected majority filter fails two and the constrained variant fails all four.
The reproducible experiment records are under
`data/processed/volume-inference-2026-09-28b/`.

The private eight-scan mesh gallery remains the checkpoint in docs/25. These
point-cloud corrections do not improve its mesh outlines or automatic symbols,
and no new field accuracy score is implied.

## Verification and remaining work

Checkpoint `e480549` includes geometry commit `3dfd057` and the station-linked
native export. The integrated suite passes **664 tests with 11 strict expected
failures**, with actual Therion 6.3.4 and Survex cavern/dump3d enabled; no tests
were skipped. The known failures are volume-inference defects, not waived accuracy
acceptance. Final trunk/network replays reproduce the tables above exactly and
include the new adjacency diagnostics.

Finished-map acceptance still needs independently measured stations/checks,
reliable passage-versus-rock inference, recovered missing coverage, independently
labelled feature truth, readable native label layout and a surveyor's complete
editing/acceptance workflow. Literal text compatibility and numerical-runtime
portability also remain limited. These verified components advance the goal;
they do not complete it or establish navigation suitability.
