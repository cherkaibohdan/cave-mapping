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
