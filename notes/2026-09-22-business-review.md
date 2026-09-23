# Business review after inspecting a private mesh and map

2026-09-22 — Codex. Recommendation, not a confirmed commercial decision. Local inspection at
code revision `ac876078ee4867c831f78d234eff1fc2ebbc4336`; competitor documentation checked on
2026-09-22. Original files and identifying images remain private and are not attached to GitHub.

## Judgment

Pursue a narrowly scoped assisted drafting product. The supplied artifacts make the workflow
concrete, but do not yet establish accuracy, time savings, demand, or a profitable company.
Ian's practical experience and access to cartographers are useful discovery advantages. The
product must earn its place by reducing the work required to finish an accepted map.

Proposed promise: **Turn an existing cave scan into an editable drafting base tied to the
surveyor's stations, with uncertain or missing regions flagged, so the surveyor finishes faster.**
Station ties, reliable extraction, uncertainty flags and usable exports are requirements to
validate, not capabilities established by this inspection. Hardware remains outside this test.

## What the files establish

| Observation | Meaning and limit |
|---|---|
| The 51.9 MB GLB contains 273,799 stored vertices and 426,180 triangles, with embedded textures. | It is an already reconstructed surface mesh, not the original raw LiDAR returns. Accepting common mesh exports should be part of the input proposition. Device, reconstruction settings and calibration provenance remain unknown. |
| The existing loader returned 150,000 finite 3D points in 18.8 seconds, with about 1.07 GB peak process memory on this machine. | This input is manageable. This was a loader-only smoke test; no registration, centerline, dimensions, native import or full pipeline was run. Runtime is not customer time saved. |
| The mesh bounds after Y-up conversion span about 20.43 × 22.03 × 9.71 file units. | The loader assumes metres. Physical scale still needs a known measurement; bounding-box extent cannot be compared directly with survey traverse length. |
| Orthographic views show a broad open chamber/entrance and a short narrowing end. The PDF depicts a longer narrow extension with terminal features. | The GLB may cover only part of the mapped cave. Same-cave identity and overlapping coverage must be confirmed before comparing them. No accuracy number is justified from visual resemblance. |
| The PDF contains plan and longitudinal profile, a scale/north indication, symbols and interpreted field observations. Its credits describe scanning and drafting. | The target is richer than geometry. Airflow, historical observations and final cartographic choices require additional evidence or human input. The map's independent survey provenance is unconfirmed. |

The PDF has two pages, of which the second is blank. No station/control table was visible.
If the map was drafted from this scan, agreement with it can test drafting resemblance and
editing effort, but cannot establish independent measurement accuracy. Obtain station data or
reserved check dimensions with their provenance and uncertainty.

The mesh becomes one connected component after a small seam-welding tolerance; apparent raw
fragmentation is not evidence of thousands of scan failures. It nevertheless has open boundaries,
including possible natural openings. The current extraction code uses interior filling, so
performance on this open geometry needs testing; loading it does not demonstrate extraction success.
Preview slices are exploratory slabs along a global principal axis, not station-linked sections.

Private measurements and scripts are retained locally under
`data/private/evaluation-20260922/`, excluded from Git. Input files remain in their original local
location. The [glTF specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)
defines the format convention; it does not validate this file's physical calibration.

## Competition changes what we should promise

- [Cave Outliner](https://github.com/jariarkko/cave-outliner) documents STL-to-SVG plans,
  outlines, dimensions, cross-sections, depth maps and tunnel centerpoints. It is a BSD-licensed
  work in progress. Direct GLB input and trusted native station integration are not established
  by that README. It is a relevant extraction baseline, not proof the problem is already solved.
- [CaveWhere's 2026.4 notes](https://github.com/Cavewhere/cavewhere/blob/master/release_notes/2026.4.md)
  describe GLB/glTF import, survey-station ties, scale/orientation calibration and scan morphing.
  Its [official downloads](https://cavewhere.com/downloads/) currently offer 2026.4.3 installers.
  The reviewed notes do not establish automatic extraction of previously untraced vector walls,
  centerlines or sections. Scan import and alignment alone would be weak differentiation.
- [Therion](https://therion.speleo.sk/) is an established free workflow for survey-based maps
  and models. Working with an existing cartographic workflow may be more valuable than replacing it.

These are documented capabilities, not results of running competitors on the private sample.
Our advantage must be less total work, trustworthy geometry and easy correction. Neither an
AI label, a viewer, nor an export button is enough. Evaluate whether an integration or plugin
delivers that advantage before building a separate comprehensive editor.

## Who might pay, and why the current pitch is insufficient

The ten-minute-model/ten-hour-map account is a promising interview lead, not a measured baseline.
Observe which hours are tracing, alignment, repair, field interpretation, symbols, layout and
review. Automating only a small fraction would weaken the offer even if the demo looks good.

The proposed customer list mixes users, organizations and budget owners. Cave clubs and serious
cavers can be excellent design partners; equipment spending alone does not establish a software
budget or recurring demand. Interview people who already own suitable scans and deliver maps
against a funded job or deadline: survey/cartography contractors and cave-management projects are
candidate segments, not validated buyers. Record the payer, last comparable purchase, jobs per year,
cost of delay, required deliverable, procurement route and data-sharing constraints.

Start by testing a per-job assisted service or processing credits. An annual subscription requires
evidence of recurring use. Do not automatically apply the earlier $900 pilot hypothesis to this
sample. A quote should follow agreed coverage, deliverables, correction allowance and measured
delivery effort. Track compute, support, acquisition and all founder labor at an explicit
replacement rate. Positive contribution is necessary but does not cover company overhead or
prove profit. Adjacent engineering/mining work has different buyers and acceptance requirements;
it remains a separate hypothesis, not an automatic expansion market.

## Next evidence and proposed gates

1. **Confirm the inputs.** Ian identifies the device/app, export settings, known scale,
   overlapping coverage, map production method, station/control data and private-use permissions.
2. **Observe one real mapping job.** Time each step and distinguish observed time from recalled
   estimates. Identify the person with purchasing authority and the work a saved hour would enable.
3. **Run three bounded matched trials**, including one incomplete or difficult scan. Compare the
   actual workflow and strongest relevant incumbent baseline with our assisted draft at an agreed
   final quality. Include setup, obtaining controls, calibration, importing, edits, review and
   downstream repairs. Use comparable passages or vary order to limit practice effects. Reopen and
   edit the delivered file in the customer's actual tool; check scale, station identity, passage
   connections and missing coverage. Report independent dimensional checks separately from map
   resemblance. Proposed initial gate: **at least 50% less total human time at accepted quality**
   on each scoped trial. This is a decision threshold, not an observed saving or a statistically
   representative result; aim for larger savings as the workflow improves.
4. **Test payment.** After a useful result, seek two independent budget owners willing to pay for
   bounded pilots, preferably beyond close friends, and one repeat purchase or funded follow-on.
   No outreach or quote has been sent by this review. Record accepted prices and fully costed
   delivery. Praise, free use and equipment ownership do not pass the payment gate.

Three trials and two buyers would justify a next iteration, not a market-size or profitability
claim. If free tools already remove the valuable hours, seek a narrower integration or stop that
feature. If correction costs consume the saving, fix the workflow before selling it. If users
value it but funded demand is rare, revise the buyer/offer instead of assuming subscriptions.

Ian's revised Schatten pitch is stronger because it describes a concrete workflow and admits
pricing is unknown. Strengthen it further by naming these tests, separating testers from payers,
and presenting time savings and survey accuracy as questions the project will answer.
