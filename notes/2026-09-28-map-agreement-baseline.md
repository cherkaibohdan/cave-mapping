# 2026-09-28 Map agreement baseline: automatic plan drafts vs Ian's hand-drawn maps (Claude)

> **Superseded by docs/22-five-cave-comparison.md (Codex, bbeeed2).** Codex's audit found three errors in the
> crops used here (`data/private/maps/maps.json`): cave B's crop omitted the distal continuation, a text exclusion
> on cave A cut a real wall, and cave E's sheet has separate upper and lower plans of which only the lower was used.
> It also scores the exact exported SVG rings rather than a re-sampled scan and disables reflection. Cite docs/22.
> The numbers below are kept for the record only. The wall-offset finding (no systematic outward wall bias) used
> caves C and A main, and should be rechecked on the corrected crops before it is relied on.

Tool: `scripts/eval_vs_map.py` (commit c429a0f and later). Private inputs: Ian's eight GLB scans (five caves) and
the five map sheets from `origin/ian-initial-work`; plan-view crop boxes and scale bars in the ignored
`data/private/maps/maps.json`. Cave names are withheld here; the key is in that private config.

## Method
- Map passage = plan-view crop, ink threshold, adaptive gap sealing, hole fill, text/leader removal.
- Draft = `plan_outlines` walls (the max extent for a vertical pit that gets no walls), rasterised at the map's own
  scale bar. The mesh-draft pipeline (`draft.py`) uses the same `plan_outlines`, so this scores both pipelines' walls.
- Pose = rotation + translation fitted to maximise overlap; mirror images allowed only as a diagnostic.
  Scale is NOT fitted: it is the drawn scale bar. Multi-scan caves: each scan placed on its own, then unioned.
- Metrics: IoU; precision = share of draft inside the drawn passage; recall = share of the drawn passage covered.

## Results (outline.py at c429a0f and at 9ea0373: identical, so Codex's very-low-clearance change did not move walls)
| Cave | Map header | Scans | IoU | Precision | Recall |
|------|-----------|-------|-----|-----------|--------|
| A | Scanned + drafted | 2 | 0.865 | 0.911 | 0.945 |
| B | Scanned + drafted | 2 | 0.742 | 0.965 | 0.763 |
| C | Surveyed | 1 | 0.701 | 0.808 | 0.842 |
| D (vertical pit, extent layer) | Surveyed | 1 | 0.683 | 0.683 | 1.000 |
| E | Scanned + drafted | 2 | 0.518 | 0.819 | 0.585 |

## What this does and does not show
- Shows: at the drawn scale, the software's automatic plan reproduces the passage layout of four of five maps
  at IoU >= 0.68, with no manual editing. The 0.6 threshold was chosen after seeing these numbers; treat it as a
  proposed acceptance line, not a pre-registered one.
- Does not show independent survey accuracy. Three maps say the scan was the drafting source. The two "Surveyed"
  maps may be independent, but how they were drawn is unconfirmed (questions in notes/2026-09-28-questions-for-ian.md).
- Scale check: for the two single-scan caves, a free-scale search prefers 0.85-0.9 of the scale bar (IoU rises to
  0.76 / 0.84). `scripts/eval_wall_offset.py` then shrank/grew each full-coverage draft by a constant distance:
  | Cave | Layer | Best offset | IoU at 0 -> best |
  |------|-------|-------------|------------------|
  | C | walls | +0.05 m | 0.701 -> 0.703 |
  | A (main scan) | walls | -0.15 m | 0.712 -> 0.717 |
  | D | extent | -0.20 m | 0.683 -> 0.820 |
  Walls show no systematic outward bias, so no outline change is indicated. D's gap is the max-extent layer being
  wider than drawn walls, as expected. C's better fit at 0.9x is therefore a scale disagreement between scan and
  scale bar (about 10%), not a drafting offset: a question about the capture device and the map, for Ian.
- Cave E: about a third of the drawn plan has no scan coverage; the second scan's placement is uncertain
  (mirrored at fine search, unmirrored at coarse search) and may belong to a lower level drawn elsewhere on the sheet.
- Small partial scans can sit inside a large drawn area almost anywhere; high precision for them is weak evidence.

## Rerun
```
.venv/bin/python scripts/eval_vs_map.py --out data/processed/map_eval_fast                 # working tree
.venv/bin/python scripts/eval_vs_map.py --out data/processed/map_eval_fast --outline-ref HEAD
```
About 20 s per scan after the point caches exist.
