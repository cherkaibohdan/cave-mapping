# Terra software acceptance — 2026-09-23

## 2026-09-28 update

The original gates remain targets. Current execution evidence and failures are recorded in
[docs/21](21-accuracy-and-safe-use.md). Broader centerline comparison now uses symmetric,
arc-length-weighted distance and actual branch segments: all four declared cases fail the complete
accuracy gate. Native serialization passes independently of field accuracy. Eight private mesh
robustness cases complete, but no independent matched measurements or navigation approval exist.
No gate is waived by low fit residuals or by accepting candidate features in the reviewer.

These are engineering targets, not claims already achieved. Bohdan authorized an eight-hour implementation sprint on 2026-09-23. The deliverable is a local tool that produces a reviewable, editable map draft from a scan. A viewer or dense-looking drawing is insufficient.

## Release gates

| Gate | Acceptance target | Evidence required |
|---|---|---|
| Input integrity | Finite valid geometry, deterministic transforms and sampling; bounded input, intersections and raster allocations; actionable rejection instead of exhausting memory | Invalid, oversized, transformed-scene and reversed-winding fixtures |
| Actual geometry | Candidate objects follow observed geometry; no random rock outlines; uncertain surface roles remain explicit | Analytic floor/block/ceiling/overhang/stacked fixtures; no rocks on a smooth floor or ceiling-only protrusion |
| Block detection | Known isolated block centroid within 0.5 model m and footprint IoU at least 0.5 | Held-out synthetic configurations, separate from parameter development fixtures |
| Sections | Closed analytic mesh section dimensions within numerical tolerance and area within 1%; open/unresolved slices have no numeric area | Rectangular and polygonal circular tubes, open shells, disconnected passages, coplanar edges |
| Outlines | Analytic boundary p95 within two cells and area error within 20%; real-scan area spread under 20% over 0.08/0.10/0.12 model m where plan is applicable | Analytic fixtures and all eight supplied meshes; stability is not accuracy |
| Vertical geometry | Flag unsuitable plan views and deliver a labeled profile showing actual projected geometry; no invented connections across gaps | Shaft and stacked geometry fixtures, private vertical scan outputs |
| Editable product | SVG layers for walls, candidates, changes, sections, profile and annotations; stable feature IDs; metadata and feature JSON; measured frame/scale assumptions | XML/layer/coordinate checks and visual inspection in an editor |
| Existing survey workflow | Native Survex processing has no errors/warnings; exported topology and anchoring match the declared input | Analytic networks and controlled native import. Exported inferred stations are not measured survey stations |
| Runtime | Initial supported small-scan envelope: under 60 seconds and 2 GB process peak RSS per supplied mesh; larger inputs rejected or explicitly bounded | Per-process measurements, exact parameters and revision, no extrapolation to untested data |
| Centerline baseline | Mean ≤0.5 m, p95 ≤1 m, ≥95% coverage within 1 m, length error ≤3% over the declared synthetic scope | Full-scope synthetic truth and branch-aware distance evaluation |

Every benchmark must include failures and omissions. Freeze the test inputs, parameters, seed and revision. Keep real source data, cave identities, locations and detailed derived maps in ignored private folders. Track only sanitized aggregate results.

## What these gates do not establish

The main supplied hand-map reference was drafted from the same scan. The provenance of other references, including the pit profile added on 2026-09-23, remains unconfirmed. Aligning a same-scan reference to generated maps can measure drafting resemblance and symbol precision/recall, but cannot establish independent survey accuracy. Manual annotations need a stated counting protocol, frozen coverage and uncertain labels; missing annotations are not zero errors.

Independent accuracy requires station/control provenance and held-out measurements. Commercial usefulness requires a surveyor to finish the map, accept it, and measure the entire job. The proposed business gate remains at least 50% combined labor saved on each of three comparable accepted jobs, with evidence of payment/repeat demand recorded separately (docs/10-commercial-validation.md). No software benchmark substitutes for those observations.

## Baseline at 27948bf

The committed baseline contains 43 unit tests. The first integrated mesh revision passes those plus 60 new tests (103 total). Synthetic 120 m / 0.4 m replay: mean centerline distance 0.518 m, p95 1.465 m, reference coverage 94.03%, length error −0.0067%, width/height mean errors 9.97%/11.40%, runtime 2.3 seconds on this machine. The first three proposed centerline gates are not yet met.

Two metric defects were reproduced and sent to Claude in g-037: the point-cloud section area estimator severely underestimates a complete analytic ellipse; concatenated branch evaluation can count invented connecting segments. Those measurements cannot support accuracy claims until fixed and replayed.
