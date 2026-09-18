# Prototype validation handoff — 2026-09-18

Review snapshot: 2026-09-18 17:27:56 UTC. Base commit: `7ad6b379247f1a9bd44c20d8bf85d17c037bd5d4`, with uncommitted `centerline.py` changes and an untracked `scripts/run_cloud.py`. Claude is actively changing the pipeline. This is a read-only code/artifact review, not a rerun, benchmark certification, or acceptance decision. No code was changed or tests run for this review. Cave identifiers and coordinates are deliberately omitted.

The pipeline produces useful draft artifacts. Before a paid pilot, we need evidence that a surveyor can import, align, inspect, and finish those artifacts within the agreed scope.

## Evidence available

- Saved [synthetic metrics](../data/processed/synthetic/metrics.json): mean centerline distance 0.314 m; p95 1.022 m; length error +2.08%; mean width/height errors 9.48%/10.66%; recorded runtime 5.5 s. These describe a saved run, not the changing working tree.
- A locally inspected non-synthetic summary records 2,415,466 loaded points, 387.6 m of centerline, 94 stations, 93 sections, and 62.4 s. Its exports demonstrate execution, but no reference survey comparison or input provenance manifest accompanies that summary. It does not establish accuracy or time saved.
- Its saved overview shows a jagged vertical trace, locally displaced centerline, and incomplete sections. The current uncommitted `recenter()` and extra smoothing in [centerline.py](../src/cavemap/centerline.py) target these trace problems. Whether they improve accuracy is unverified; the old image must not be presented as current-code performance.
- The non-synthetic summary reports median area 10.1 m² and median width/height 10.35/8.52 m. These medians are not paired measurements and cannot prove an area error. Together with open section outlines, they justify checking individual fills before using area commercially.

## Proposed paid-pilot acceptance checks

1. **Native format is usable.** [export.py](../src/cavemap/export.py) writes Survex, CSV, and SVG; this review did not verify a native application import. Open the delivered files in Ian's chosen workflow, confirm units, station identities, leg bearings, LRUD orientation, and editable outlines, then save the edited result. Record application/version and import warnings. Do not promise native Compass or Therion project export from the current exporter.

2. **Registration is evidenced.** [run_cloud.py](../scripts/run_cloud.py) subtracts an origin offset; this is not registration to an existing survey. Obtain matched control stations, document units and the fitted transform, and report control residuals plus independent checks where available. Agree the tolerance with Ian before scoring. If only geometry-based alignment is available, disclose that limitation and avoid treating the alignment fit itself as independent accuracy evidence.

3. **Branches survive or omissions are explicit.** The extractor can return multiple paths, but the real-cloud runner measures and exports only `cl.paths[0]`. Compare delivered coverage with the input/reference, including junctions and any loops. For a deliberately single-passage pilot, label the crop and excluded branches. Any omitted passage or failed extraction must appear in the delivery report instead of silently becoming an apparently complete map.

4. **The reference measures the intended thing.** Agree whether the target is a geometric passage centerline, existing surveyed station legs, or drafted walls. Score each agreed product separately after registration. [evaluate.py](../src/cavemap/evaluate.py) reports estimated-to-reference distance statistics and reverse coverage, plus nearest-sample dimension errors; it does not currently provide all station-leg, loop, LRUD, and outline checks listed in [the concierge plan](../docs/06-concierge-run.md). Also reconcile the harness difference: synthetic sections use original points, whereas the real runner uses downsampled points. Keep manual checks explicit until implemented.

5. **Memory fits the agreed input.** [io.py](../src/cavemap/io.py) loads a file before applying `max_points`; [centerline.py](../src/cavemap/centerline.py) allocates dense grids from spatial extent. Record peak resident memory on the pilot machine, input size/extent, crop, and voxel settings. Establish a supported input envelope and an actionable refusal/cropping path before accepting larger scans; a point-count setting alone is not a peak-memory guarantee.

6. **Unreliable areas are flagged.** [sections.py](../src/cavemap/sections.py) closes and fills a rasterized section, without a reliability flag. Inspect representative complete and incomplete sections against their points; record retained coverage and whether the fill is enclosed. Suppress or mark uncertain area values when that check fails. Apply the same disclosure principle to passage-shell leakage and missing sections.

For the first paid pilot, freeze a small, agreed scan/survey pair and the exact code/settings, complete these checks, and have Ian time his corrections. Report import success, geometric results, exclusions, correction time, and capture/processing effort separately. Existing proposed thresholds remain proposals until Ian confirms them; this review changes no product direction.
