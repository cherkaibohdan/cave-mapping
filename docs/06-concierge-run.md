# Concierge run: first real scan, done by hand plus our prototype

Goal: on ONE of Ian's caves that has both a LiDAR scan and a finished manual survey, produce our
draft survey products, measure accuracy against the manual survey, and time every step. This gives
Schatten real numbers and tells us what to automate first.

## Inputs we need from Ian
- The point cloud (LAS/LAZ/E57/PLY). Device and capture app noted.
- The manual survey data: centerline file (Survex .svx/.3d, Compass .dat/.plt, Therion .th, Walls .srv,
  or a TopoDroid export) and the drafted map (PDF/SVG/Therion .th2).
- Which survey stations are visible or marked in the scan, if any (flagging tape, reflectors, cairns).
  If none, we align on geometry alone and say so.

## Steps and what we time
| # | Step | Tool | Who | Timed? |
|---|------|------|-----|--------|
| 1 | Inspect the cloud: point count, extent, noise, gaps, people/gear | CloudCompare, our `io.load_points` | Claude | yes |
| 2 | Clean: remove people, gear, obvious outliers | CloudCompare SOR filter, manual crop | Claude | yes |
| 3 | Register scan to survey stations (rigid transform on 3+ matched stations, or ICP to the survey-derived centerline if no stations) | our code | Claude | yes |
| 4 | Run pipeline: centerline, stations, cross-sections, plan walls | `cavemap` | Claude | yes |
| 5 | Export Survex .svx and SVG; open in Aven next to Ian's data | Aven / Inkscape | Claude, Ian | yes |
| 6 | Ian marks every correction he would make before signing the map | Ian | Ian | yes, this is the key number |
| 7 | Ian estimates how long his original drafting took for the same passage | Ian | Ian | recall, not timed |

## Accuracy metrics (all computed by `cavemap.evaluate`)
- Centerline: mean, 95th percentile, and max distance between our line and the survey centerline;
  total length difference; loop-closure style check on any loops.
- Station-to-station: for each pair of consecutive survey stations, compare survey leg length to the
  distance along our centerline between the nearest points. Report as percent.
- Dimensions: at each survey station with LRUD data, compare our left/right/up/down to theirs.
- Outlines: overlay our plan walls on the drafted map; measure offset at 20 sampled points.

## Acceptance thresholds (proposed; surveyors confirm in interviews)
- Centerline within 0.5 m mean, 1.0 m at 95th percentile, for a walking passage scanned with a
  handheld SLAM device. Phone LiDAR will be worse; we report what we get.
- Leg lengths within 3%.
- LRUD within 15% or 0.3 m, whichever is larger.
- Ian's correction list is under one hour of work for a passage that took him a day to draft.

## Output of the run
- `data/processed/<cave>/`: cleaned cloud, centerline CSV, .svx, .svg, metrics JSON, overlay figures.
- `notes/YYYY-MM-DD-concierge-<cave>.md`: timings per step, Ian's correction list verbatim, what broke.
- One paragraph in the Schatten plan under "How we check accuracy and measure time saved."

## What we will probably learn
- Registration is the hard part when stations aren't marked in the scan.
- The plan-view walls need proper outline tracing, not just left/right extents.
- Ian's corrections will cluster around symbology and floor detail, which the scan cannot see under
  water or breakdown. That is fine; those are the parts we leave to the human.
