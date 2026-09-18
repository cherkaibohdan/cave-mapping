# Open questions

Status: G = guess, E = evidence from interviews, D = decided.

## From Schatten
| # | Question | Status | Current answer |
|---|----------|--------|----------------|
| 1 | Who pays, how much? | E | Federal units pay for scans (no $ public); karst geotech bills $5-20k per investigation; conservancies do not pay; cavers won't. research/04 |
| 2 | How often do surveyors need this? | E | Continuous for project cavers (Jewel Cave adds 2-3 mi/yr by volunteers); per contract for consultants; every 10-20 yrs for show caves. research/04, 06 |
| 3 | Hours of processing per survey? | E | Drafting 1:1 to 1.5:1 vs underground time; 180-200 h digitizing per 5-10 km. No published number for scan-to-map; we will measure it. research/05 |
| 4 | Paid, research, or hobby? | D | Hobby is distribution and test data; institutions and consultants are customers. docs/09 |
| 5 | Adjacent markets? | E | Keep karst geotech and AML; junior mining as software wedge; ignore tunnels, sewers, BIM. research/06 |

## Ours
- What scans does Ian actually have? Device (iPhone/iPad LiDAR, GeoSLAM ZEB, Leica BLK2GO, Faro?), file formats, point counts, which caves, and do matched manual surveys exist for the same passages?
- ANSWERED (research/02): US = Compass and Walls + Illustrator; UK/EU = Survex and Therion; Europe also cSurvey, VisualTopo. Prototype exports Survex today.
- What survey formats do our target users live in? Therion (.th/.th2), Survex (.svx), Compass (.dat/.plt), Walls, TopoDroid exports. The output must drop into their existing workflow or it won't be trusted.
- Registration: how do we tie the scan to existing survey stations so the output matches the legacy centerline?
- What does "trust" mean to a surveyor? Probably: centerline within a few cm/m of the DistoX line, cross-section dimensions within ~10%, and no hallucinated passage.
- Is the deliverable a finished map or a 90% draft that a human finishes? (Hypothesis: 90% draft in an editable format. Nobody will accept a black box.)
- Course/semester deadlines and what "test an initial version this semester" needs to look like.
- Ownership of scan data from collaborators. Cave locations are sensitive; we need a data-handling stance early.

## Hardware
Parked per Schatten. Note: iPhone/iPad LiDAR already democratized capture for cavers (Scaniverse, Polycam,
3D Scanner App). Caveatron exists as a DIY caver-built scanner. The software gap is real regardless of device,
so hardware is not on the critical path.
