# Market map (revised 2026-09-18 with sourced numbers)

Sources: `research/04-market-and-customers.md`, `research/06-adjacent-markets.md`. Numbers marked (a) are assumptions.

## Core cave segments
| Segment | How many | Budget | Do they pay for surveys or scans today? | Likely $/yr per buyer (a) |
|---------|----------|--------|------------------------------------------|---------------------------|
| Federal cave units (NPS, USFS, BLM) | NPS 81 parks with cave resources, 14 with cave staff; USFS >100 forests; BLM 4 state programs | Appropriations, cooperative agreements | Yes for scans: Carlsbad (1,030 setups, 74B points), Wind Cave tour routes, Blanchard Springs; Amistad final maps completed "through contractor Zara Environmental" (price and terms not stated). No dollar values published | $5-25k per project |
| Show caves | ~100 NCA members US; >1,200 worldwide; 144M visitors/yr | Ticket revenue, ~EUR 2B sector | Episodic: Capricorn Caves scanned for bridge and boardwalk engineering; most never have | $5-25k one-off |
| Karst geotech consultants | Dozens of specialist firms plus general geotech in karst states | Client fees | Yes for investigations: $3.5-7.5k residential, $5-20k+ commercial sinkhole studies. Use GPR and borings, not in-void LiDAR | $2-10k/yr |
| Cave conservancies | ~20 US; SCCi revenue $661k FY2025, most others far smaller | Donations, grants | No evidence of paid surveys; all volunteer | $0-2k |
| State surveys and agencies | 11 NSS state surveys; VA DCR karst program on "limited state funds" | Small | Data management yes, tools no | $1-5k |
| Academic (CRF, NCKRI, universities) | CRF revenue $291k; NCKRI seed grants to $25k | Grants | They scan for free and are competitors as much as customers | $0-3k |
| Grottos and cavers | 8,000+ NSS members, 210-250 grottos; ~20k organized cavers US+FR+UK | Personal | Buy gear and $25-50 software; prefer free | $0-200 |

US cave TAM scenario: about $1.1-1.7M/yr. Global: $6-8M/yr. Built on assumed prices; a scenario, not demand evidence.

## Adjacent segments
| Market | Fit with cave engine (1-5) | Incumbent crowding (1-5) | Evidence of paying | Verdict |
|--------|---------------------------|--------------------------|--------------------|---------|
| Karst geotech void characterization | 5 | 2 | Wolf Creek Dam karst wall $584M; DOTs pay for borings, dye tracing, geophysics; nobody offers scan-to-void-geometry | Keep, test in 60 days |
| Abandoned mine lands | 4 | 2 | $725M/yr federal grants through 2036; 319k historic maps; no 3D scan workflow found | Keep, bundle with karst |
| Junior miners, legacy workings | 4 | 3 | Contract scans of historic workings for digital twins; big operators served by Emesent at $100k+ | Keep as software wedge |
| Show caves | 5 | 1 | Episodic capital projects | Part of core, not adjacency |
| Planetary analogs | 5 technical, 1 commercial | 2 | NASA PSTAR, ESA contracts | Grants and datasets only |
| Tunnels | 2 | 5 | Amberg, VMT, Leica own it; mm tolerances | Ignore |
| Sewers, storm drains | 2 | 4 | PACP video coding, crawlers | Ignore |
| Underground BIM | 1 | 5 | Enterprise platforms | Ignore |
| Cave rescue | 4 | 1 | No budget | Goodwill only |

## Tools we interoperate with or displace
- Survey and drafting: Therion, Survex, Compass ($25), Walls (free), TopoDroid, SexyTopo, Cavewhere, Illustrator/Inkscape.
- Point clouds: CloudCompare (free, what users use today), GeoSLAM Connect, Emesent Aura, Leica Cyclone 3DR ($500-7,200/yr), Register 360, FARO Scene, ReCap.
- Capture: phone LiDAR apps, Mandeye (<EUR 1,000 DIY), Caveatron, ZEB Horizon (~$38-42k), BLK2GO (~$56-60k), Hovermap (quote).
- Direct precedents, none productized as a station-linked survey-format workflow: Cave Outliner (open source, STL to SVG plan and sections, https://github.com/jariarkko/cave-outliner), Mandeye + HDMapping CloudCompare recipe for plans and profiles, ERC-Karst pc-processing centerlines, CaveView.js plan rendering, Cavewhere LiDAR-as-notes roadmap. Benchmark Cave Outliner and Mandeye before claiming novelty.

## Wedge (PROPOSED in docs/09-strategy.md, not decided)
Caves are the proving ground and distribution channel. First paying customers: federal units holding
scans without maps, and karst geotech consultants. Pricing model open (see comms/decisions.md). Engine built for any irregular void.
