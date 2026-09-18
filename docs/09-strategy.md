# Strategy after the first research pass (2026-09-18)

Synthesis of `research/01-06` (about 300 sources) plus the prototype results in `docs/08`. Every number
below traces to a URL in those files. Guesses are labeled.

## The one-paragraph thesis

The pain is real, specific, and unsolved: nobody can turn a cave point cloud into an editable,
native-format cave map. Users have asked for exactly this since 2019, Therion has carried it as an
open issue since 2022, and every documented workflow ends with a human tracing raster slices by hand.
Our prototype already produces the bones of the answer in seconds. The catch is that cave surveying is
volunteer labor and the cave-only market is roughly one to two million dollars a year in the US. So
caves are the wedge and the proving ground, not the business. The engine is "irregular, GPS-denied void
in, survey-grade deliverable out." The money is in karst geotechnical void characterization, abandoned
mine hazard mapping, and junior miners digitizing legacy workings, funded to get there by NSF SBIR and
Virginia's matching programs.

## What we now know

### The problem (research/05, 02)
- Top pain, 13 independent sources: no credible workflow from point cloud to a 2D cave map.
- Drafting takes as long as the underground work. A 5 km cave needed 450 h of survey and cartography plus
  at least 200 h of digitizing. Maps lag data by years.
- Scans today become fly-throughs and models, not maps. Cartographers call them "a model, not a map"
  because they lack a centerline, stations, and symbology.
- Registration to an existing survey and merging scans is manual. ICP "failed to converge" for a
  professional archaeology team; they hand-aligned in Register 360.
- Nobody has published hours from cloud to finished map. That number is ours to own.

### The money (research/04, 06)
- Traditional cave survey costs zero cash. NSS has about 8,000 members, down from a 12,000 peak.
- Who pays today: federal agencies for scans of flagship caves (Carlsbad, Wind, Blanchard Springs) and one
  contracted map (Amistad via Zara Environmental). No dollar values published. Karst geotech firms charge
  $3.5k-7.5k residential and $5k-20k+ commercial per sinkhole investigation. Show caves scan episodically
  for boardwalk engineering.
- Bottom-up US cave TAM: $1.1-1.7M/yr. Global: $6-8M/yr. Three-year obtainable: $60-150k/yr.
- Adjacent proof that the category pays: Emesent has Hovermap at 200+ mine sites and raised US$17M in
  2026; FARO bought GeoSLAM for $45.8M; boom-mounted cavity scanners exceed $100k; Cyclone 3DR runs
  $500-7,200/yr.
- Best adjacencies by fit and lack of incumbents: karst geotech void characterization (fit 5, crowding 2)
  and abandoned mine lands ($725M/yr federal grants through 2036, no 3D scan workflow found). Junior
  miners digitizing historic workings are the one adjacency with proven repeat willingness to pay.
- Ignore: tunnels, sewers, BIM, rescue, heritage.

### The technology (research/01, 03)
- Capture is commoditizing. A cave-capable SLAM scanner is now under 1,000 euros DIY, phone LiDAR is
  free, handhelds are $30-60k, and every tier produces LAS/LAZ/E57/PLY. Hardware is not our problem.
  Schatten was right.
- Drift is the technical core: 2-5% of distance open-loop, 0.1% with loops and control. The community's
  proven recipe is hybrid: a fast DistoX polygon for control plus a scan for detail. Our software should
  fuse the two.
- The algorithms exist in pieces: Laplacian contraction for centerlines (used on 16 real caves), cloth
  simulation for floor/ceiling, slab cross-sections, trajectory-based profiles. Nobody has assembled them
  into a product with survey-format output.
- Hardest unsolved: readable maps (symbology, multi-level generalization), non-rigid fusion of drifted
  scans with legacy centerlines, and no labeled natural-cave dataset for machine learning.
- Best public benchmark: KarstConduitCatalogue, 16 real karst caves with centerlines and DistoX tie
  points. Needs registration at SwissUBase.

### Our prototype (docs/08)
- End to end in about 60 s on a real 300 m lava tube: centerline within 1.0 m mean of the published
  reference, cross-sections, plan walls, Survex and SVG export. Synthetic tests at 0.3 m centerline error
  and about 10% dimension error.

## Decisions I propose

1. **Position as "finish the map," never "replace sketching."** The skeptic camp is real and vocal.
   Our ally is the moderate "complement, not replacement" majority.
2. **The centerline with stations is the product's spine.** Every output ties to survey stations, reports
   closure and residuals in BCRA/UIS grade language, and imports into Therion, Survex, Compass, Walls.
3. **Local-first, no coordinate upload.** Land managers restrict survey data; cavers fear footfall. This is
   a selling point, not a constraint.
4. **Free for individual cavers, paid for institutions.** Cavers are distribution, test data, and the
   library of validated maps. Institutions pay per project.
5. **Design the engine for any irregular void from day one.** Project coordinates, roof thickness, volume,
   and GIS export are the only additions karst geotech needs. Do not build cave-only abstractions.
6. **Fund with grants, not revenue, for the first 18 months.** NSF SBIR Phase I up to $305k, next
   deadlines Nov 4 2026 and Mar 4 2027 (Project Pitch first). VIPC matching. W&L Connolly competition.
7. **Own the proof point.** Publish "X hours of scanning to a finished Grade-N map in Y hours" against
   the 180-200 h digitizing baseline. Instrument every pilot.

## Risks, honestly

| Risk | Severity | Mitigation |
|------|----------|------------|
| Cave market too small to sustain a company | High | Wedge strategy above; test karst geotech interest within 60 days |
| Cavewhere or Ariane's Line ships scan import first | Medium | They lack the algorithms and the station-tied output; move fast, consider partnering with Cavewhere |
| University labs do this for free (CAST, JMU, USF) | Medium | They deliver models, not maps, and only for flagship caves. We deliver maps to everyone else |
| Floor/ceiling classification fails on real caves, as it did in Belize | Medium | Human-in-the-loop editor; ship the 90% draft |
| Schatten judges the plan on cave revenue alone | Medium | Present caves as the proving ground and the adjacency as the business, with the SBIR path |
| Ian's data does not include matched scan and survey pairs | Medium | KarstConduitCatalogue provides 16 benchmark caves regardless |

## Next 30 days
1. Concierge run on Ian's first pair, or on KarstConduitCatalogue if his data lags.
2. Eight to ten interviews, including at least two karst geotech consultants and one agency cave specialist.
3. Register scans to a survey centerline (the feature everyone asks for) in the prototype.
4. Draft the NSF SBIR Project Pitch.
5. Send Schatten the plan.
