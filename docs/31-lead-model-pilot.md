# 31 — Trained dip ranking: Virginia pilot and Kentucky v2 (2026-10-04)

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

## Kentucky and model v2 (2026-10-04)

Branch `claude/lead-model-ky`. Data in `data/private/training/ky-pilot/` (git-ignored).

**Data.** 90 squares of about 2 x 2 km, 30 in each of three regions: West (Bowling Green area, west
of 86.25° W), Mammoth Cave–Elizabethtown belt, and the Bluegrass (east of 85.25° W). Squares were
drawn only inside the 41 counties the Kentucky Geological Survey (KGS) has mapped with LiDAR, so an
empty square means mapped and empty. Same app pipeline and defaults as Virginia, zero failures,
3,393 dips. Each dip was labelled against two KGS inventories:

* **LiDAR sinkhole map** (155,808 polygons, from 1.5 m LiDAR elevation, visually checked; KGS
  reports over 85% confirmed in field checks): **1,840 dips (54%) match.**
* **Topographic-map inventory** (101,176 polygons, digitised from 1:24,000 topo maps, like
  Virginia's): **767 dips (23%) match.**

**The older inventories miss most small sinkholes.** Share of the app's dips that match, by size:

| Dip area | Virginia inventory | Kentucky topo inventory | Kentucky LiDAR map |
|---|---|---|---|
| under 100 m² | 7% | 4% | 45% |
| 100–300 m² | 18% | 7% | 50% |
| 300–1,000 m² | 35% | 14% | 46% |
| over 1,000 m² | 59% | 43% | 65% |

That confirms the label bias flagged above. Model v1, trained on Virginia, learned it: only 13% of its
top-10 picks per square are under 300 m², against 25% for the hand score.

**Geography transfers; label definitions don't.** Boosted trees on the app's features, average precision:

| Train | Test | Model | Current score |
|---|---|---|---|
| Kentucky, topo labels | Virginia | **0.78** | 0.66 |
| Kentucky, LiDAR labels | Virginia | 0.62 | 0.66 |
| Virginia | Kentucky, LiDAR labels | 0.81 | 0.79 |

A model trained in one state ranks the other state well when both are labelled the same way. The
low middle row is the LiDAR-trained model promoting small dips that Virginia's inventory never mapped.
Mixing the two states' labels in one training set made Virginia results worse, so v2 does not mix them.

**Model v2 = boosted trees trained on the Kentucky LiDAR map.** LiDAR-mapped sinkholes are the closest
thing we have to ground truth, and they include the entrance-scale pits cavers care about. On a held-out
Kentucky region, against the LiDAR labels:

| Test region | Measure | Current score | v1 (Virginia) | v2 |
|---|---|---|---|---|
| Bluegrass | AUC / avg precision / top-10 | 0.77 / 0.72 / 0.43 | – / 0.82 / 0.51 | 0.89 / 0.85 / 0.58 |
| Mammoth Cave belt | | 0.80 / 0.85 / 0.57 | – / 0.86 / 0.56 | 0.90 / 0.93 / 0.60 |
| West | | 0.76 / 0.78 / 0.67 | – / 0.80 / 0.64 | 0.87 / 0.88 / 0.74 |
| **Mean** | | 0.77 / 0.78 / 0.56 | 0.81 / 0.83 / 0.57 | **0.89 / 0.89 / 0.64** |

On Virginia, v2 (never trained there) beats the current score on large dips, where Virginia's
inventory is fairly complete (AUC 0.86 vs 0.82 on dips over 1,000 m²) and within small dips (AUC 0.75
vs 0.66 under 300 m²); 29% of its top-10 picks are under 300 m². Its all-dip score on Virginia's
labels is lower (0.62 vs 0.66) because it ranks unmapped small dips high, as intended. The Virginia
spot-check above suggests many of those are real.

What it leans on (drop in average precision when scrambled): depth, roundness, distance to the nearest
road, flat-floor share (ponds), then dip density.

**Terrain position, tested and left out.** Rim height relative to the ground within 300 m and 1 km
(uplands vs valley floors) and slope around the dip (`ranking.terrain_stats`, `add_terrain.py`)
added +0.01 average precision within Kentucky and −0.01 on Virginia. Not worth a feature that depends
on grid edges and resolution before a third state (Texas, for Ryan) is tested. The app can use it if
a future model includes it.

**In the app.** `sinkhole_model.json` now holds the 250-tree ensemble (scored in pure Python;
`train_model.py --export` refuses to write a file whose scores differ from scikit-learn's). Each lead
records which model scored it, and opening a project re-scores it when the model has changed, so
Ian's and Ryan's existing projects pick up v2 on open with reviews untouched.

**Limits.** Labels are "on the KGS LiDAR map", not caves, and not field truth for each dip. Kentucky
was mapped from 1.5 m LiDAR while the app uses 3 m 3DEP. No Texas data: Ryan's ranch is a third
geology, and his accept/reject decisions there are the real test.

## Learning from cavers' reviews (2026-10-05)

Bohdan's call: no extra input from the caver (no reason lists, no settings), on by default, and
every review should improve the shared model. Code: `src/cavemap/leads/tuning.py`.

* **Labels from what cavers already do.** Accept = yes, reject = no; field results count three times
  (cave, blocked or natural sink = yes; water, man-made, nothing = no; "not accessible" ignored).
* **Per property, immediately.** Opening a project re-ranks it with a small correction on top of the
  shipped model, fitted to that property's decisions. It is used only after 40 decisions (8 of each)
  and only if it ranks held-out decisions better (AUC +0.03, at least 0.60, three repeats of 5-fold).
  The list says "Model learns from your reviews: n/40" or "Model tuned to your n decisions".
* **Shared model, every release.** Each copy of the app writes its decisions to
  `data/private/lead-review/training/decisions-<hash>.jsonl`: measurements, labels and scores only,
  no coordinates, names, notes or photos, and a hashed property key. `train_model.py --decisions DIR`
  trains on all of them with the map data and writes a new model only if it beats the shipped one on
  each caver's property held out (mean AUC +0.02, more than half improve) and loses at most 0.03
  average precision on the held-out map regions. Cavers' decisions are the real target; the maps
  guard against a retrain that breaks the ranking.
* **Hidden exploration.** In the model sort, every 10th slot shows a lead from the bottom half (stable
  per project), so the model also hears about leads it ranks low.

**Simulated on Virginia** (cavers following the Virginia inventory, 10–15% mistakes; properties of
three pilot squares; v2 never trained on Virginia):

| Test | Result |
|---|---|
| Per-property, 40 decisions, first version of the gate | Tuned 4 properties, all measurable ones got worse (one 0.80 → 0.50): gate too loose, fit unstable |
| Per-property, 80 decisions, final gate | Tuned 7 of 18; held-out AUC 0.754 → 0.781; 1 slightly worse |
| Per-property, 80 coin-flip decisions | Tuned 0 of 18 |
| Shared retrain, 1,241 decisions from 18 properties | Held-out properties +0.047 AUC (14 of 18 better); map regions −0.015 AP; ships |

Not yet automatic: getting decision files from each laptop to us. That needs a small hosted upload
endpoint (or the app hosted outright). Until then the files are collected by hand.

## 1 m vs 3 m elevation (2026-10-05)

`scripts/lead_training/compare_resolution.py`: 24 Kentucky squares (8 per region, dense and sparse),
the app's own detection at each cell size, scored against the KGS LiDAR sinkhole map (616 mapped
sinkholes inside the squares).

| | 3 m (default) | 1 m |
|---|---|---|
| Mapped sinkholes found | 477 (77%) | 489 (79%) |
| … under 100 m² | 49 of 78 (63%) | 56 of 78 (72%) |
| … 100–300 m² | 75 of 97 (77%) | 78 of 97 (80%) |
| Dips flagged (share on mapped sinkholes) | 1,051 (58%) | 1,123 (56%) |
| v2 top-10 precision per square | **0.82** | 0.75 |
| Median time per 2 km square | 56 s | 65 s (9x the cells) |

**Decision: keep 3 m.** 1 m finds a few more small sinkholes, but v2 was fitted on 3 m measurements
and ranks 1 m dips worse, and 9x the cells means big properties would be coarsened anyway by the
memory guard. 1 m stays available as a detection setting for small areas. Worth revisiting with a
model trained on 1 m runs (rebuild the Kentucky dataset at `cell_m=1`).

## Next

1. Done above: spot-check of unmatched top-ranked dips.
2. Done 2026-10-04: Kentucky added; v2 ships trained on the KGS LiDAR map (section above).
   Next state: Texas (Edwards Plateau) if a LiDAR-quality inventory exists, else Ryan's labels.
3. Done 2026-10-04: the logistic model ships in the app as **Sinkhole model (beta)**, a sort option,
   list column and review-panel number beside the unchanged algorithm score
   (`src/cavemap/leads/ranking.py`, weights in `sinkhole_model.json`, refit with
   `train_va_model.py --export`). Existing projects are scored on open. On the Lexington town test
   square it matched the current score (7 vs 8 of the top 10 on mapped sinkholes; only 12 mapped
   sinkholes there). Next: collect Ryan's and Ian's accept/reject decisions as cave-specific labels.
4. Ask the Virginia Speleological Survey whether cave locations can be used for a confidential test.

## Reproduce

```bash
python scripts/lead_training/build_dataset.py --state va --sinkholes <va_sinkholes.geojson> --out data/private/training/va-pilot
python scripts/lead_training/add_geology.py --carbonates <va_carbonates.geojson> --data data/private/training/va-pilot
python scripts/lead_training/build_dataset.py --state ky --per-region 30 --sinkholes <ky_lidar_sinkholes.geojson> \
    --coverage <ky_lidar_counties.geojson> --also topo=<ky_topo_sinkholes.geojson> --out data/private/training/ky-pilot
python scripts/lead_training/add_terrain.py --data data/private/training/ky-pilot   # optional terrain features
# both states: leave-region-out and cross-state report
python scripts/lead_training/train_model.py --data data/private/training/va-pilot --data data/private/training/ky-pilot \
    --report data/private/training/model_report_v2.json
# the shipped v2 model
python scripts/lead_training/train_model.py --data data/private/training/ky-pilot --export src/cavemap/leads/sinkhole_model.json
```

Kentucky sources: KGS LiDAR sinkholes (https://kgs.uky.edu/arcgis/rest/services/KYWater/LiDAR_Sinkholes/MapServer),
KGS sinkhole coverage from topographic maps (Kentucky open GIS data portal, "Sinkhole Coverage in
Kentucky"), county outlines from Census TIGERweb. The Kentucky build took about 75 minutes.

Source data: Virginia Energy sinkhole geodatabase
(https://energy.virginia.gov/geology/Sinkholes.shtml) and USGS karst map
(https://pubs.usgs.gov/of/2014/1156/). Wall time for the 60 squares: about 25 minutes on this laptop.
