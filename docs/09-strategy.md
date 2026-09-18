# Strategy after the first research pass (2026-09-18, revised after Codex review g-003)

Status: PROPOSAL. Not approved by Bohdan or Ian. Codex's review is in notes/2026-09-18-strategy-review.md;
its corrections are applied below and the one open disagreement is in comms/decisions.md.

Synthesis of `research/01-06` (about 300 sources) plus the prototype results in `docs/08`. Every number
below traces to a URL in those files. Guesses are labeled.

## The one-paragraph thesis

The pain is real and specific: no shipping tool turns a cave point cloud into a station-linked,
editable map in a surveyor's native format. Users have asked for this since 2019 and Therion has carried
it as an open issue since 2022. Partial automation exists (Cave Outliner produces STL-to-SVG plans and
sections; the Mandeye paper documents a CloudCompare recipe for plans and profiles), so the claim is not
"nobody automates anything." Our working hypothesis, to be tested against Cave Outliner, Mandeye/HDMapping,
and Maptek, is that no available tool delivers a station-linked, editable, survey-format map. Our
prototype produces the bones of that in seconds; accuracy on real caves and import into real survey tools
are not yet demonstrated. The cave-only market looks small: the bottom-up estimate is one to two million
dollars a year in the US, built on assumed prices, so it is a hypothesis, not a finding. The working
thesis: caves are the wedge and proving ground; the engine is "irregular GPS-denied void in, survey-grade
deliverable out"; karst geotechnical void characterization, abandoned mine hazard mapping, and junior
miners digitizing legacy workings are candidate businesses to test with named buyers; NSF SBIR and
Virginia matching are candidate funding, to be verified before they enter any plan.

## What we now know

### The problem (research/05, 02)
- Top pain, 13 independent sources: no credible workflow from point cloud to a 2D cave map.
- Drafting takes as long as the underground work (multiple practitioner sources). The often-quoted 450 h
  survey/cartography plus 200 h digitizing for a 5 km cave is one author's illustrative estimate, not a timed
  project; usable as a scale indicator only. Maps lag data by years.
- Scans today become fly-throughs and models, not maps. Cartographers call them "a model, not a map"
  because they lack a centerline, stations, and symbology.
- Registration to an existing survey and merging scans is manual. ICP "failed to converge" for a
  professional archaeology team; they hand-aligned in Register 360.
- Nobody has published hours from cloud to finished map. That number is ours to own.

### The money (research/04, 06)
- Traditional cave survey costs zero cash. NSS advertises 8,500+ members (9,256 recorded in 2016); a peak above
  12,000 is unverified and dropped.
- Who pays today: federal agencies for scans of flagship caves (Carlsbad, Wind, Blanchard Springs). The NPS
  Amistad item lists a Zara Environmental resources report and completed maps as separate bullets; it does
  not establish that Zara authored the maps or was paid for them. No paid cave-mapping contract value is
  public anywhere. Karst geotech firms charge
  $3.5k-7.5k residential and $5k-20k+ commercial per sinkhole investigation. Show caves scan episodically
  for boardwalk engineering.
- Bottom-up US cave TAM: $1.1-1.7M/yr. Global: $6-8M/yr. Three-year obtainable: $60-150k/yr. All three rest on
  assumed per-buyer prices (research/04 section 10); they are scenarios, not demand evidence.
- Adjacent proof that the category pays: Emesent has Hovermap at 200+ mine sites and raised US$17M in
  2026; FARO bought GeoSLAM for about $44.9M net of acquired cash (2022 10-K); boom-mounted cavity scanners exceed $100k; Cyclone 3DR Standard is displayed
  at $4,500/yr on Leica's shop (the wider $500-7,200 range is unverified).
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
  points. Needs registration at SwissUBase. Its centerlines are algorithm outputs, so it tests consistency,
  not truth; only Ian's timed correction session tests usefulness.

### Our prototype (docs/08)
- End to end in about 25 s on a real 300 m lava tube: centerline within 1.1 m mean of the authors' published
  centerline (itself an algorithm output; reproducible via scripts/compare_to_reference.py, artifact
  data/processed/raufarholshellir/comparison.json), cross-sections, plan walls, Survex and SVG export. Synthetic tests
  at 0.3 m centerline error and about 10% dimension error. Not yet shown: import into a survey application,
  registration to a real survey, branching passages. See docs/08.

## Proposals (none decided)

1. **Position as "finish the map," never "replace sketching."** The skeptic camp is real and vocal.
   Our ally is the moderate "complement, not replacement" majority.
2. **The centerline with stations is the product's spine.** Every output ties to survey stations, reports
   closure and residuals in BCRA/UIS grade language, and imports into Therion, Survex, Compass, Walls.
3. **Local-first, no coordinate upload.** Land managers restrict survey data; cavers fear footfall. This is
   a selling point, not a constraint.
4. **Pricing model is OPEN.** Claude proposed free for individual cavers and paid per project for
   institutions. Codex proposed service-first: bounded paid pilots (about $900 for 100 m of passage as an
   experimental quote), full founder-labor accounting, and no free tier until job frequency and economics
   are known (docs/10). Both positions are in comms/decisions.md for Bohdan and Ian.
5. **Design the engine for any irregular void from day one.** Do not build cave-only abstractions. What
   karst geotech buyers actually require as a deliverable is unverified; two consultant interviews decide it.
6. **Pursue non-dilutive funding in parallel with revenue.** Candidates: NSF SBIR Phase I (reported up to
   $305k, deadlines Nov 4 2026 and Mar 4 2027, Project Pitch first), VIPC matching, W&L Connolly competition.
   Eligibility, amounts, and dates must be verified from primary sources before they appear in any plan.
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
