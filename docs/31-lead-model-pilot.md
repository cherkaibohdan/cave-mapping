# 31 — Trained dip ranking: Virginia pilot (2026-10-04)

Branch `claude/lead-model`. Code in `scripts/lead_training/`. Data, labelled dips and per-square
results stay in `data/private/training/va-pilot/` (git-ignored); this note carries no coordinates.

## Question

Can a model trained on public sinkhole maps rank the app's dips better than the current
hand-weighted score (docs/30)? "Better" means more mapped sinkholes near the top of the list a
caver actually looks at, on ground the model has never seen.

## Method

1. **Squares.** 60 squares of about 2 x 2 km across Virginia's karst, chosen at random with a fixed
   seed: in each of three regions (southwest below 37.4° N, central 37.4–38.2° N, north above
   38.2° N), 12 squares with ten or more mapped sinkholes, 5 with one to nine, and 3 empty squares
   next to mapped karst.
2. **Dips.** Each square ran through the app's own server with default settings (USGS 3DEP at 3 m,
   detector, road and water context). Zero failures; 2,249 dips.
3. **Labels.** A dip counts as a sinkhole if its outline is within 10 m of a polygon in the Virginia
   Energy DGMR sinkhole inventory (2023-07 update, 51,371 polygons statewide, digitised from topo
   maps and aerial photos, not field-verified). 779 dips (35%) matched.
4. **Features.** What the app already measures: depth, mean depth, area, width, roundness,
   depth/width, flat-floor share, pond flag, distance and kind of nearest road, mapped water,
   distance to the nearest other dip and number of dips within 250 m. Optional bedrock from the
   USGS karst map (Open-File Report 2014-1156): on exposed carbonate or not, and distance to it.
   Square type, region and inventory counts are never features.
5. **Models.** Gradient-boosted trees (scikit-learn) and a logistic regression, against the current
   score.
6. **Testing.** Train on two regions, test on the third, all three ways. Neighbouring squares never
   leak between training and test.

## Results

Held-out region; boosted trees without bedrock features (bedrock did not change the results, see
below).

| Test region | Measure | Current score | Trained model |
|---|---|---|---|
| Central (incl. Lexington) | AUC | 0.82 | 0.88 |
| | Average precision | 0.74 | 0.85 |
| | Top 10 per square, dense squares | 0.75 | 0.85 |
| North | AUC | 0.74 | 0.88 |
| | Average precision | 0.57 | 0.75 |
| | Top 10 per square, dense squares | 0.58 | 0.76 |
| Southwest | AUC | 0.76 | 0.85 |
| | Average precision | 0.62 | 0.76 |
| | Top 10 per square, dense squares | 0.75 | 0.81 |

The trained model beats the current score on every measure in every held-out region. Logistic
regression captures most of the gain, so the improvement is not an artefact of a flexible model.

**What it learned** (drop in average precision when a feature is scrambled): mean depth matters
most, then area, then **distance to the nearest road** (dips hard against roads are mostly culvert
ponds behind embankments), then roundness. Mean depth outranks maximum depth: a sinkhole is a
bowl, while many false dips are a single deep pit or a shallow sheet.

**Bedrock.** Dips on mapped carbonate match the inventory 37% of the time against 16% off it, but
adding bedrock to the model changed nothing measurable, because 89% of sampled dips are already on
carbonate. Its value is choosing where to search, not ranking within a karst square. It also helps
explain the sparse and empty squares: 5% and 0% of their dips match.

## What this does not show

* **Sinkholes are not caves.** The labels say "in the state sinkhole inventory". Nothing here
  measures cave entrances.
* **The labels are biased.** The inventory came from topographic maps and air photos, so it favours
  large, obvious sinkholes and misses small ones. The model is partly learning what a map digitiser
  could see. Small entrance-scale pits may be ranked too low, which matters for cavers. An
  "unmatched" dip is not confirmed junk.
* **One state, 60 squares, 3 m cells.** No 1 m runs, no Kentucky or Tennessee yet, no field checks.
* **Pilot scale.** Each region has 20 squares; the gain is consistent across all three regions but
  confidence intervals were not computed.

## Spot-check: are the "false" top dips really false? (2026-10-04)

`scripts/lead_training/spot_check.py`. The 50 highest-ranked dips the inventory did *not* match
(out-of-region model scores 0.82–1.00) were shuffled with 20 high-ranked matched dips (known
sinkholes) and 20 of the lowest-ranked unmatched dips. Claude graded all 90 blind from a 220 m
USGS aerial photo with the dip outline and the app's terrain close-up, then joined the key.

| Group | Called sinkhole | Unclear | Called not |
|---|---|---|---|
| Top-ranked, not in inventory (the question) | **31 (62%)** | 9 | 10 |
| Known sinkholes (control) | 16 | 2 | 2 |
| Lowest-ranked, not in inventory (control) | 2 | 0 | 18 |

* The reviewer recognised 80% of known sinkholes and rejected 90% of low-ranked dips, so the calls
  carry signal. Correcting for those rates, roughly 60–75% of the top-ranked "misses" look like real
  sinkholes absent from the state inventory. Measured precision in the results table above is
  therefore a lower bound; the real top-of-list precision is higher.
* The 10 clear rejections: road or embankment fill 4, quarries 2, farm ponds with dams 2, a stream
  channel and one man-made rectangle. Roads remain the main residual error.
* Two of the reviewer's control "misses" were very large (5,000 and 39,000 m²) inventory basins
  that look like valleys or ponds from the air; the inventory includes compound karst basins.
* Both low-ranked dips the reviewer called sinkholes were small and shallow (0.65 and 0.83 m deep).
  This fits the label-bias concern above: small shallow sinkholes are under-represented in the
  inventory, so the model learns to rank them low.
* One grader (Claude), from imagery, not the field. A caver's grading would be better evidence.

## Next

1. Done above: spot-check of unmatched top-ranked dips.
2. Add Kentucky (≈101,000 inventory polygons, partly LiDAR-derived, which reduces the small-sinkhole
   bias) and test across states.
3. Done 2026-10-04: the logistic model ships in the app as **Sinkhole model (beta)**, a sort option,
   list column and review-panel number beside the unchanged algorithm score
   (`src/cavemap/leads/ranking.py`, weights in `sinkhole_model.json`, refit with
   `train_va_model.py --export`). Existing projects are scored on open. On the Lexington town test
   square it matched the current score (7 vs 8 of the top 10 on mapped sinkholes; only 12 mapped
   sinkholes there). Next: collect Ryan's and Ian's accept/reject decisions as cave-specific labels.
4. Ask the Virginia Speleological Survey whether cave locations can be used for a confidential test.

## Reproduce

```bash
python scripts/lead_training/build_va_dataset.py --sinkholes <va_sinkholes.geojson> --out data/private/training/va-pilot
python scripts/lead_training/add_geology.py --carbonates <va_carbonates.geojson> --data data/private/training/va-pilot
python scripts/lead_training/train_va_model.py --data data/private/training/va-pilot [--no-geology]
```

Source data: Virginia Energy sinkhole geodatabase
(https://energy.virginia.gov/geology/Sinkholes.shtml) and USGS karst map
(https://pubs.usgs.gov/of/2014/1156/). Wall time for the 60 squares: about 25 minutes on this laptop.
