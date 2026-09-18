# Plan for Prof. Schatten (DRAFT, not sent)

Target length: one page. Fill in from interviews; replace every [bracket].

## 1. Who we sell to first, and what they use now
First users: [N] cave surveyors and preserve managers in Ian's network who already collect LiDAR scans
(devices: [list]) and draft maps in [Therion / Compass / Illustrator].
Today the scan and the map are separate workflows: the scan is viewed in CloudCompare or the vendor app,
and the map is still drafted from sketches and DistoX shots. Scans rarely make it into the published map.

First paying customers: [conservancies / agency cave programs / karst consultants], who [contract surveys / need
defensible maps for management plans]. Current spend: [$ per survey or per year, from interviews].

## 2. The specific work we take off their hands
From a registered point cloud we generate:
- passage centerline (tied to their existing survey stations),
- wall outlines in plan view,
- cross-sections at chosen stations and at fixed intervals,
- dimensions (width, height, floor area, volume per passage segment),
- an editable draft map in their native format ([Therion .th2 / SVG / DXF / GeoPackage]).
The human still does: symbol placement judgment, naming, final cartography. We aim to remove
[X] of [Y] hours per survey, the drafting-from-scratch part.

## 3. How we check accuracy and measure time saved
- Ground truth: Ian's [N] caves with both a scan and a manually produced survey of the same passages.
- Accuracy: station-to-station distance error of our centerline vs. the DistoX centerline; cross-section
  width/height at stations vs. manual measurements; visual overlay of outlines on the existing map.
  Acceptance threshold set by surveyors in interviews: [e.g., centerline within X%, dimensions within Y%].
- Time: have [2-3] surveyors time their current process on one survey, then time the same survey with our
  draft as the starting point. Log every correction they make; corrections are the roadmap.

## 4. Pricing and semester testers
Pricing hypothesis: free for individual cavers up to [N] scans/month; [$ per project] or [$ per year]
for organizations. Based on [interview quotes].
Semester testers: [names/orgs], each with existing scan + survey pairs. Success this semester means
[e.g., 3 testers say the draft saved them time and they would pay].

Hardware: parked. Phone LiDAR and existing handheld scanners cover capture; the gap is software.
