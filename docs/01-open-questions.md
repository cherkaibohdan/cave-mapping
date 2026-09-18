# Open questions

Status: G = guess, E = evidence from interviews, D = decided.

## From Schatten
| # | Question | Status | Current answer |
|---|----------|--------|----------------|
| 1 | Who pays, how much? | G | Land managers / conservancies and karst consultants have budgets. Hobby cavers mostly don't. |
| 2 | How often do surveyors need this? | G | Hobby project caves: a few trips a month, drafting lags by months/years. Consultants: per contract. |
| 3 | Hours of processing per survey? | G | Drafting a Therion/Illustrator map is commonly 3-10x the underground time. LiDAR cleanup adds hours per scan session. Need real numbers. |
| 4 | Paid, research, or hobby? | G | All three exist. Wedge decision pending interviews. |
| 5 | Adjacent markets? | G | Mines/tunnels already served by Emesent, GeoSLAM, Maptek (expensive). Karst geotech, storm drains, utility tunnels less served. |

## Ours
- What scans does Ian actually have? Device (iPhone/iPad LiDAR, GeoSLAM ZEB, Leica BLK2GO, Faro?), file formats, point counts, which caves, and do matched manual surveys exist for the same passages?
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
