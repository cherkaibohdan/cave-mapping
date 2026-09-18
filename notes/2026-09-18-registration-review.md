# Registration and export review — 2026-09-18

Reviewed using the [engineering code-review skill](/Users/bohdancherkai/.codex/plugins/cache/claude-cowork/engineering/1.1.0/skills/code-review/SKILL.md). Scope: registration, survey import, export, and their current test/runner integration. These are in-progress changes, not a finished release.

Snapshot taken after 2026-09-18 17:48:22 UTC, base commit `13356d0c530d742c461bfd74dd70d520db88c547`. Code and focused reproductions are isolated at `/private/tmp/cavemap-registration-review-20260918-174822`; `manifest.json`, `reproduce.py`, and `results.json` preserve inputs/results. No working pipeline files or scans were changed; no heavy scan or full synthetic pipeline was run. Line references below refer to this snapshot.

## Findings

**[P1] Reject degenerate controls before reporting a successful fit.** [register.py](../src/cavemap/register.py), lines 49–66, checks only pair count. Three collinear controls can report RMS 0 although rotation around their line remains undetermined. Reproduction: controls `(0,0,0),(1,0,0),(2,0,0)` with a true 90° roll fit perfectly, while the held-out point `(0,1,0)` is misplaced by 1.414 m. Repeated source controls return NaNs; a nondegenerate source mapped to one repeated destination returns scale 0 and RMS 0. This could collapse or misorient a cloud while appearing accurate. Validate `(N,3)` shape, finite coordinates, usable spread/rank in both sets, and positive finite scale. Reject rank below two; flag poor conditioning separately. Regression cases: duplicate, collinear, nearly collinear, collapsed target, and ordinary non-collinear planar controls. Fit residuals must not substitute for independent check points.

**[P1] Preserve per-quantity units and block settings when reading Survex.** [survey_io.py](../src/cavemap/survey_io.py), lines 46–65 and 82–86. A 10-foot leg followed by `*units tape metres` and a 10-metre leg ends at 6.096 m instead of 13.048 m because metres never resets `tape_scale`. Setting only compass to grads also scales a 45° clino to 40.5°; a 10 m leg then has elevation 6.494 m rather than 7.071 m. Exiting an anonymous feet block likewise leaves later metre legs in feet. Implement quantity-specific conversion and restore the complete settings stack on `*end`, or reject these supported-looking inputs. Regression cases should cover explicit resets, nested blocks, independently specified compass/clino units, and unit factors. Survex specifies quantity-specific units and restoration of settings across blocks. [Official format documentation](https://survex.com/docs/manual/datafile.htm#units)

**[P1] Fail explicitly on unsupported directives that change station identity or geometry.** [survey_io.py](../src/cavemap/survey_io.py), lines 67–73 and 93–108, silently skips such directives. A two-traverse example joined with `*equate b child.x` returns coordinates only for the first traverse, despite retaining the second traverse's leg. `*fix A 0 0 0` followed by `a b 10 0 0` similarly fails to propagate. `*declination 90 degrees` is ignored, leaving a nominal northward leg northward rather than eastward. Survex equates join station aliases, its default station-name handling folds case, and declination adjusts compass bearings. [Format semantics](https://survex.com/docs/manual/datafile.htm#equate), [default case behavior](https://survex.com/docs/manual/compass.htm)

Limited parser scope is acceptable; silent coordinate corruption is the defect. Until implemented, reject unsupported geometry-bearing directives such as declination, calibration, coordinate-system changes, includes, and equates, report unresolved components, or require coordinates resolved by Survex. Preserve fully qualified station names in the chosen path. The documented absence of loop adjustment is an explicit limitation, not a newly discovered bug.

**[P2] Handle perfect alignment before ICP's strict trimming.** [register.py](../src/cavemap/register.py), lines 93–96. `icp_polyline(A, A)` for the three-point straight line above raises `AssertionError: need at least 3 matched stations`: all distances are zero, so `d < percentile(d, 90)` retains none. Use a convergence check and a minimum-correspondence rule that handles tied distances. A straight-line case may instead be rejected explicitly as underdetermined, but it must not fail accidentally in trimming. Add identical, translated, tied-distance, and too-few-correspondence regressions.

## Integration and validation gates, not completed-feature regressions

- [run_cloud.py](../scripts/run_cloud.py), lines 14–28 and 54–57, does not yet expose registration. [export.py](../src/cavemap/export.py), lines 26–48, emits numbered stations and relative legs without a fixed position or link to existing station IDs. Supplying coordinates beginning at `(100,200,30)` retains the eastward leg but loses the origin in exported content. Before claiming station-tied export, provide an explicit control-to-survey mapping and frame/anchor strategy, then verify in the native application. Avoid assigning real survey IDs to nearby generated stations unless the correspondence is justified.
- [test_registration.py](../scripts/test_registration.py) is a demonstration with printed metrics and no assertions. Its station fit maps the perturbed scan back to truth: expected scale is `1/1.03 ≈ 0.970874`, with inverse rotation, not the forward transform printed at line 36. Add explicit inverse-transform and held-out checks. Its ICP comparison uses the same truth polyline as alignment target, so it measures fit, not independent real-world accuracy.

## Ratings and positives

| Dimension | Rating for this snapshot |
|---|---|
| Correctness | Changes required: four reproducible findings above |
| Maintainability | Changes required: explicit parser contract, assertions, and named correspondence records |
| Performance | Not benchmarked; small reproductions only |
| Security | No concrete issue found in this bounded local review |

The ordinary six-point inverse-transform check passed: RMS `1.25e-15`, expected inverse scale recovered, and maximum rotation-element error `3.33e-16`. The rotation implementation corrects reflections. Per-control residuals and explicit `icp_geometry_only` labeling are useful foundations. The basic export bearing convention and importer vector convention agree for an eastward leg.

## SHA-256 snapshot identities

```text
src/cavemap/register.py       e0a3223c9e668ad0797673fbb377d4a0565ba7663f1b72b1c8291d621fb4939a
src/cavemap/survey_io.py      c7d3aafcc55e3133708de7ffb5a986f3b0aef445a43aadca45f339746a7d2691
src/cavemap/export.py         599ee23cf7b18afd1c272fe0a3af930fd6458717e1943bb8a056a790565ec603
scripts/test_registration.py f1754c3e44b6a4160afa9faa3d5147bf7b5901b735f34ed2831c3ed81a2d3085
scripts/run_cloud.py         44f83fbdf415c65c95e4f795b24aeeffeee2c8c61797af428d2839e706ef7db7
```

Recommendation: address the silent-fit/import failures before treating this registration layer as pilot-ready. Native import and real scan/survey acceptance remain separate checks.

## Follow-up — 2026-09-18 19:22 UTC

Read-only comparison against `a8bb65621322a9923606cc68c7e873b822f2255c` (after `b9993d2` and `95afb4f`): `register.py`, `survey_io.py`, `test_registration.py`, and `run_cloud.py` still exactly match the SHA-256 identities above. All four snapshot findings therefore remain applicable; no fixes to those findings were observed. No focused reproduction or pipeline was rerun. README records a pause requested by Bohdan; this follow-up does not resume Claude or pipeline development.

`export.py` now has SHA-256 `95e260213af2d706b43650dc403a2d128cb08c2f0c8da231d3680acc44092e97`. Its existing functions are unchanged; lines 97–123 append `survex_network()`, using generated branch stations and shared junction labels. New `network.py` supplies separate branching extraction, and `test_network.py` demonstrates it. Correct current wording is **experimental branch extraction/export exists as a separate API; the main cloud runner still processes its selected single path**. The existing-station mapping and export anchoring gate remains open; generated shared junction IDs are not a mapping to Ian's survey stations. README also says native Survex import has not yet been checked.

One static validation caution in the new demonstration: `test_network.py:30–32` concatenates branch point arrays before calling `centerline_error()`. That function densifies consecutive points, including artificial links between separate branches. Consequently its printed coverage can include places absent from every real branch: two segments spanning x=0–1 and x=9–10 would falsely cover x=5 through the concatenation link. Measure distance to each actual branch/segment union instead. This is a code observation, not a rerun or full review of the new network implementation.
