# Market map (hypotheses, 2026-09-18)

## Segments
| Segment | Who | Budget source | What they use now | Pain we could take | Likelihood to pay |
|---------|-----|---------------|-------------------|--------------------|-------------------|
| Hobby project cavers | Grotto members, NSS, long-running cave projects | Personal / grotto dues | DistoX + TopoDroid/SexyTopo, Therion, Survex, Compass, Walls, Illustrator/Inkscape | Drafting backlog; scan data that never becomes a map | Low per person, but huge community and strong word of mouth. Free/cheap tier for distribution. |
| Cave conservancies / preserve managers | SCCi, NSS-owned preserves, state land trusts | Grants, donations, sometimes state contracts | Contract volunteer surveyors; maps for management plans and access | Turnaround; consistent, defensible maps for planning | Medium. They have small but real budgets. |
| Federal / state agencies | NPS, USFS, BLM, state parks cave specialists | Appropriated funds, contracts | Contract surveys, GIS (ArcGIS), some GeoSLAM/BLK2GO | Inventory at scale, GIS-ready outputs, monitoring change | Medium-high but slow procurement. |
| Show caves | Commercial cave operators | Operating revenue | Occasional hired survey | Safety, insurance, development planning, visitor maps | Medium, infrequent. |
| Karst / geotechnical consultants | Engineering firms working on sinkholes, dams, foundations, karst hazards | Client fees | Terrestrial scanners, CloudCompare, Cyclone, ReCap, CAD | Void characterization deliverables, fast | High per project. Fewer, larger deals. |
| Academic researchers | Speleogenesis, paleoclimate, biology | Grants | Custom scripts, CloudCompare, MATLAB/Python | Morphometrics: volumes, cross-section stats | Medium, grant-timed. |
| Mines / tunnels | Mine surveyors, tunnel inspectors | Operating budgets | Emesent Hovermap, GeoSLAM Connect, Maptek, Leica | Already well served at high price | High, but crowded and incumbent-heavy. Not a wedge. |
| Underground utilities | Storm drains, sewers, utility tunnels, municipalities | Public works | Inspection crawlers, CCTV, some scanning | Inspection-to-report | Possible later adjacency. |

## Existing tools we must interoperate with or beat
- Survey data / mapping: Therion, Survex, Compass, Walls, TopoDroid, SexyTopo, Cavewhere
- Point cloud processing: CloudCompare (free), Leica Cyclone, Autodesk ReCap, GeoSLAM Connect, Emesent Aura
- Capture: iPhone/iPad LiDAR apps (Scaniverse, Polycam, 3D Scanner App), GeoSLAM ZEB, Leica BLK2GO, Faro, Caveatron (DIY caver device)
- Map conventions: UIS cave map symbol set; agencies want GIS (shapefile/GeoPackage) outputs

## Working wedge hypothesis
Start with **project cavers and conservancy/agency cave specialists in Ian's network** who already
capture scans and have matched manual surveys. They provide test data, trust, and word of mouth.
First paying customers are likely **conservancies, agencies, and karst consultants**, not individual cavers.
Sell the individual cavers a free or cheap tier; sell organizations per project or per year.

Revisit after interviews.
