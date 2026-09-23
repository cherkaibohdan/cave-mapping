# Business plan v1 (2026-09-22)

Integrates research/01-07, the prototype results in docs/08, Codex's verified corrections, and the first real
scan and map pair from Ian. Supersedes the thesis in docs/09 where they differ. Commercial terms remain
proposals until Bohdan and Ian confirm them in comms/decisions.md. Source for every figure is in research/.

## One line
An editable drafting assistant that helps cave surveyors turn existing scans into finished maps faster. (Same-day mapping is the ambition, not a current capability.)

## Problem
- Capture got fast; mapping did not. Phone LiDAR and handheld scanners record a cave in minutes to hours, but
  turning the scan into a map is still hand tracing in Illustrator or Therion. Practitioners put drafting at
  roughly as long as the underground work; big caves wait years for updated maps.
- Scans become "a model, not a map." They lack a centerline, stations, and symbols, so survey software and
  cartographers cannot use them directly (13 independent sources, 2019-2024).
- Fast drafting exists but lives with rare experts. "Hardware is ready but the software is petty garbage for
  most people" (US caver, 2025).
- The mapping-software projects are not solving it: no scan threads on the Survex list since 2020, Therion's
  scan feature request open since 2022, Cavewhere's 2025 release has no scan features.

## Product
A pipeline, then an app, that takes a scan (LAS, LAZ, PLY, PCD, or phone GLB/OBJ) and produces:
- passage centerlines with stations, tied to the team's existing survey when available;
- plan-view walls for passages and outlines for rooms;
- cross-sections and an extended profile with dimensions;
- exports in the formats cartographers already use: Survex today; SVG for Illustrator; Therion, Compass, Walls next;
- a closure and residual report in the grade language surveyors trust.
The cartographer keeps the judgment work: symbols, floor detail, naming. We remove the tracing.
Local-first processing: scans and locations never have to leave the user's machine.

## What exists today (be exact)
- Working prototype: point cloud or phone mesh to centerline, cross-sections, plan walls, Survex and SVG in
  under 30 seconds on a laptop.
- On a public 300 m Icelandic lava-tube scan, our centerline is within 1.1 m mean of the dataset authors'
  published centerline. That reference is itself algorithmic: a consistency check, not ground truth.
- Registration to an existing survey from matched stations recovers injected rotation and scale to within
  0.01 degrees and 0.05 percent on synthetic tests. An independent review found four edge-case bugs; queued.
- First real matched pair received 2026-09-22: a phone scan of a cave's entrance room and the hand-drafted map
  made from it. First lesson: rooms need an outline mode; the tube-centerline method fails on chambers.
- Not yet shown: accuracy against a real survey, import into a surveyor's software, time saved for a real user.

## Customers
Beachhead users (free or cheap; supply data, validation, and word of mouth): US cave surveyors and survey
projects reached through Ian's network.

Paying candidates, in order of evidence:
1. Brazil mining environmental licensing (verified in research/09). Every cave within 250 m of a licensed project
   must be mapped (MG: georeferenced, BCRA 4C/5D). ~28,400 registered caves, ~11,400 in mining titles, ~1,300-2,700
   new per year; Vale has 25 in-house speleologists and 1,758 mapped caves in Carajás (median 17.5 m). SLAM capture
   is common; drafting is still manual in AutoCAD/ZWCAD. Small, concentrated niche: a design-partner market.
   First targets: Ativo Ambiental, Brandt Meio Ambiente, Vale speleology with FCCM. Sell software, not signed maps.
2. US federal and state cave managers (NPS, USFS, BLM, state programs). They commission and hold scans of
   flagship caves; maps from them lag. Slow procurement.
3. Karst geotechnical and engineering firms (sinkholes and voids under roads, buildings, dams). Candidate only;
   their spend on accessible-void geometry is unverified (the $5k-20k range was removed per Codex g-020).
4. Show caves rebuilding trails, bridges, and lighting. Episodic projects.
5. Abandoned and legacy mine workings. Federal reclamation budgets exist (OSMRE FY2026 $679.4m per Codex g-020),
   but that is not scan-to-map demand.

## Business model (experiment, not decided)
- Next 60 days: bounded, paid, manually assisted pilots. Working quote hypothesis about $900 for up to 100 m of
  single passage, with every founder hour logged at a $50/h shadow cost (Codex's economics, docs/10).
- If pilots repeat: per-project pricing for institutions and firms ($1k-5k hypothesis), subscription for
  frequent users, low-cost or free tier for volunteer cavers. Free-tier decision waits for pilot economics.
- Reference prices: professional scan software such as Leica Cyclone 3DR Standard lists at $4,500/yr; caving
  software sells for $0-50. We price between them for organizations.

## Market (scenario, not demand evidence)
Bottom-up US cave-only scenario about $1-2M/yr on assumed prices: a proving ground, not the whole business. The
same engine applies to any irregular GPS-denied void: licensing surveys, karst geotech, legacy mines. Those
budgets are far larger; our addressable share is unmeasured until named buyers answer offers.

## Competition
- Manual: CloudCompare slices traced in Illustrator or Therion (what people do today).
- Partial automation: Cave Outliner (mesh to plan and section outlines), Mandeye/HDMapping recipe, research code.
- Mining and tunnel suites (Maptek, Leica Cyclone 3DR, Emesent Aura) extract centerlines and sections for
  engineered tunnels; enterprise-priced, CAD output, no cave formats or symbology.
- Cavewhere 2026.4 added GLB scan import with survey ties and calibration (release_notes/2026.4.md, found by Codex 2026-09-22). No automatic vector wall, centerline, or section extraction found in its notes. It is now the closest workflow to beat and a possible integration partner.
- Likely fast followers: Cavewhere, Ariane's Line.
- Our angle: station-linked, editable, survey-format output with a stated accuracy report. A hypothesis to
  prove against the above, not a claim of novelty.

## Why us
- Ian is a caver and surveyor with scans, maps, and relationships with surveyors and preserve managers.
- Bohdan builds the pipeline; the prototype exists and runs on real data.
- AI agents do research, review, and engineering in parallel under founder direction, keeping burn low.

## Milestones (next 90 days)
1. Accuracy on the first real pair: room outline mode, hand-aligned overlay, published error numbers.
2. Timed test: a surveyor drafts one passage with and without our draft; corrections logged.
3. Ten customer conversations, including Brazil licensing firms, two karst geotech firms, one agency.
4. Three written paid-pilot offers; report what budget owners approve.
5. NSF SBIR Project Pitch ahead of the 2026-11-04 Phase I deadline (reported up to $305k), eligibility checked.

## Risks
| Risk | Mitigation |
|------|------------|
| Volunteer market will not pay | Sell to licensing, agencies, and engineering; cavers are the channel |
| Accuracy not good enough to trust | Station ties, residual reports, human-finished drafts; measure on real pairs |
| Manual service work eats margin | Log all labor; automate the largest measured cost first |
| A cave-software project adds scan import | Move fast; integrate rather than compete where possible |
| Location secrecy blocks data sharing | Local-first processing; no coordinates leave the user's machine |

## Funding stance (2026-09-22, Bohdan)
Not raising. Investor conversations are to share the idea and build interest, not to ask for money.
Investor materials use no personal names for now.
