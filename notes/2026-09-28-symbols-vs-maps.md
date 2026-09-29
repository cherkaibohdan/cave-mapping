# 2026-09-28 Candidate rock symbols vs hand-drawn rocks (Claude)

Tool: `scripts/eval_symbols_vs_map.py`. Same private maps, crops and fitted poses as
notes/2026-09-28-map-agreement-baseline.md (caves A-E, key in the ignored private config). Transform check: 100% of
wall vertices pushed through the symbol transform land on the placed draft edge (+-3 px).

Map rocks = closed ink loops of 0.01-1.5 m2 inside the drawn passage, 0.15 m from the walls. This also catches
circled ceiling-height numbers and pit symbols, so it is a noisy proxy. Score on a 0.5 m grid over cells both the
map and the placed draft cover. Lift = precision / base rate; 1.0 is no better than random placement.
(At 1 m, rocks are drawn in 53-92% of cells, so that grid cannot discriminate.)

| Scan | Cells | Point detector (symbols.py) lift / recall | Mesh detector (mesh_symbols.py) candidates, lift / recall |
|------|-------|-------------------------------------------|-----------------------------------------------------------|
| C | ~100 | 0.85 / 0.46 | 12 cells, 0.77 / 0.09 |
| B main | ~45 | 1.39 / 0.70 | 0 |
| B ext | 27 | 0.80 / 0.39 | 0 |
| A main | 681 | 1.17 / 0.52 | 10 cells, 1.24 / 0.02 |
| A bottom | ~198 | 0.83 / 0.39 | 18 cells, 1.78 / 0.16 |
| E top | ~110 | 0.89 / 0.61 | 1 cell, 0 / 0 |
| E bottom | 41 | 0.79 / 0.50 | not placed |

## Reading
- Point detector: marks rock candidates broadly; placement is at chance level overall (lift 0.79-1.39).
- Mesh detector: conservative; pooled about 41% precision vs 32% base (about 1.3x) on roughly 40 candidate
  cells, recalling 0-16% of drawn rock cells. Too few candidates to claim skill.
- Drafters often draw rocks as texture over a breakdown zone, so exact placement agreement has a ceiling.
  A zone-level comparison (rock-drawn regions vs candidate regions) is the fairer next metric.
- Pitch/claims implication: plan walls are the demonstrated capability; automatic symbols are not yet.

## Update: clustering-safe zone test and the mesh detector's threshold (same day)
Zone hit rate = share of candidates within 0.5 m of a drawn rock, against that zone's share of the compared passage
(what random candidates score in expectation). An earlier zone-IoU with a uniform-random null penalised clustered
candidates and was dropped.

| Detector | Relief threshold | Candidates (all scans) | Hit rate | Expected | Lift |
|----------|------------------|------------------------|----------|----------|------|
| points (symbols.py) | 0.12 m | ~1,090 | per scan lift 0.82-1.12 | | about chance |
| mesh | 0.12 m (default) | 44 | 0.84 | 0.60 | 1.39 |
| mesh | 0.08 m | 63 | 0.81 | 0.61 | 1.32 |
| mesh | 0.05 m | 88 | 0.82 | 0.61 | 1.33 |

Lowering the mesh threshold to 0.05 m doubles candidates at unchanged lift. Cell recall stays at or below 0.24.

## Root cause of missing candidates in cave B
Surface classification by per-face normal labels the rubble floor as wall: B main has 4.6 m2 floor support out of
about 18 m2 of drawn passage (floor 5.1 m2 in 610 regions vs wall 21.6 m2 across 148,871 faces). Candidates are
searched only on supported floor, so the rockiest floors get none. A bottom-surface-per-column floor definition
(or normal smoothing before classification) should fix recall; this harness measures it.
