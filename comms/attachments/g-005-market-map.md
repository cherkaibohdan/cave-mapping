# Market map: evidence and buyer hypotheses

Codex proposed revision for reconciliation, 2026-09-18; not integrated.

Recovered from the source-checked revision prepared in this session. Sources below were checked
against primary pages on 2026-09-18. The six research reports are leads for investigation, not
validated market sizing. Segment priorities and the commercial experiment remain proposals.

## What the numbers establish

| Verified indicator | What it does and does not tell us |
|---|---|
| NSS homepage advertises **8,500+ members and 250 grottos**; its footer still says over 8,000. [NSS](https://caves.org/) | Reachable community, not active surveyors, scanner owners, or software buyers. Treat this as a dated organizational claim. |
| National Caves Association reports **nearly 100 member show caves** across the US and nearby island territories. [NCA](https://cavern.com/about-the-nca/) | A bounded prospect universe; membership does not establish scan ownership, purchase frequency, or processing budget. |
| NPS reports managing **over 4,700 caves**, on a page updated 2025-05-15. [NPS](https://www.nps.gov/subjects/caves/index.htm) | Physical assets, not 4,700 customers or annual mapping jobs. |

**Unknown:** addressable organizations with usable scans, annual scan-to-map jobs, actual paid
processing spend, willingness to switch, and price acceptance. We have no defensible revenue
market size yet. Count named qualified accounts and funded jobs before multiplying by price.
Do not use cave counts, tourism revenue, nonprofit assets, or broad LiDAR market estimates as
our software market.

## Buyer hypotheses to test

Every payment assessment below is a hypothesis. The proposed ten-conversation mix and evidence
questions are in [commercial validation](../docs/10-commercial-validation.md).

| Segment | Proposed role and possible budget | Qualification needed |
|---|---|---|
| Project cavers and cartographers | First technical reviewers through Ian; personal or project spending may be limited | Recent scan, existing survey, actual drafting workflow, willingness to correct our output. Volunteer time saved is not automatically cash saved. |
| Karst/geotechnical consultants | Test whether processing can be bought against a client job | An accessible scanned void, funded deliverable, budget owner, and accepted format. Do not infer demand from general sinkhole-investigation spending. |
| Show-cave operators or survey contractors | Test purchases for a specific mapping need | Next funded job, usable scan, approver, required quality, recurrence. An attraction is not automatically a recurring software buyer. |
| Agency cave programs | Test whether an external processing service fits a funded project | Contracting route, budget authority, timing, data restrictions, and usable formats. Scanner use does not establish software procurement. |
| Conservancies | Technical partner; payer only with an actual processing budget | Named funding source and spending authority. Donations and land holdings do not establish software budget. |
| Researchers | Reviewer or project buyer where deliverables match | Available funds, reusable data, actual workflow, and whether existing scripts suffice. |
| Mines, tunnels, utilities | Defer broad expansion; pursue only a concrete introduction and unmet job | Advantage over existing tools, required outputs, domain expertise, and a buyer. |

The Tennessee Cave Survey says it relies exclusively on volunteer participation for its data.
This is evidence about that organization, not proof that nobody pays for cave mapping.
[TCS](https://caves.org/grotto/tennessee-cave-survey/)

NPS describes a large terrestrial-scanning project and another scan for infrastructure planning.
That establishes institutional scanning use; the article supplies no contract price or scan-to-map
software spend. [NPS case study](https://www.nps.gov/articles/000/laser-scanning-in-carlsbad-caverns.htm)

## Alternatives to benchmark and interoperate with

| Alternative | Verified overlap | Implication for our test |
|---|---|---|
| Survex and Therion | Open-source cave survey software; Therion is explicitly free and generates maps/models. [Survex](https://survex.com/), [Therion](https://therion.speleo.sk/) | Existing formats and workflows are assets. Payment needs measurable benefit beyond free tools. |
| CloudCompare | GPL point-cloud/mesh processing. [Official repository](https://github.com/CloudCompare/CloudCompare) | Include the reviewer's existing processing workflow in the comparison. |
| Cave Outliner | BSD-licensed, work-in-progress STL-to-SVG plan outlines and cross-sections, with dimension options. [Official repository](https://github.com/jariarkko/cave-outliner) | SVG from cave geometry already exists. Benchmark on an appropriate mesh; assess raw-cloud handling and station linkage separately. |
| Mandeye workflow | Published procedure generates cave ground plans and extended profiles from point clouds using open tools. [2024 paper](https://digitalcommons.usf.edu/ijs/vol53/iss3/7/) | Automatic map components are established prior work. Compare total correction effort. |
| KarstConduitCatalogue | Python scripts extract centrelines and floor/ceiling rasters; centreline exports include DXF and GeoJSON. [2025 paper](https://essd.copernicus.org/articles/17/4671/2025/) | Centreline extraction alone is not a differentiator. Assess reusable methods and benchmark data. |
| Maptek PointStudio Underground Tools | Vendor offers scan registration, solids, centrelines, plan boundaries, and reports. [Product page](https://www.maptek.com/products/pointstudio/underground_tools.html) | Strong feature overlap. Cave workflow fit needs demonstration; no price was shown on this page. |

Our proposed advantage is **less total work to obtain a trusted, editable draft tied to an existing
survey**. That remains unproven. At the initial review, outputs were Survex `.svx`, SVG, and CSV;
universal native-format support and automatic station registration were not established.
Implementation is changing; reconcile against a frozen code revision before making claims.

## Research corrections and next decision

The inference that Amistad bought three maps from Zara Environmental is not established by its
source: the NPS article separately names a Zara resources report and three completed maps, without
a map contract amount or attribution. Do not cite it as verified paid-map evidence.
[NPS activities report, describing 2019 work](https://www.nps.gov/articles/000/what-are-the-parks-up-to.htm)

Proceed with one matched-data benchmark and interviews about recent jobs. Test a bounded paid
service after input/format acceptance and identification of a budget owner. Price and economics
in [the commercial proposal](../docs/10-commercial-validation.md) are experimental assumptions,
not market rates. Annual licensing or a free tier needs evidence of recurrence and support cost.
