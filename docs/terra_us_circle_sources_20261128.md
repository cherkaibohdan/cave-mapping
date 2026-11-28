# US public visitor-site circles — evidence review, November 28, 2026

29 new candidate areas were prepared from public Forest Service and National Park
Service visitor data. They supplement the existing 33 reviewed circles; they are
not a newly discovered cave inventory. No candidate was published by this script.

## Results

- 14 Forest Service cave/interpretive-site records and 15 NPS records.
- Six circles use reported **surface approaches**, plus an explicitly chosen
  250 m landmark allowance. The remaining 23 use deliberately chosen 250 m public
  visitor-site planning buffers.
- Coordinate accuracy is unknown for 27/29 source points. NPS supplies accuracy
  categories for Mossy Cave (`>=5m and <14m`) and Lakeview Drive Tunnel
  (`>=1m and <5m`). A planning buffer is never described as measured accuracy.
- Access: six Closed, thirteen Trail, five Viewpoint, three Tour, one Permit,
  one Unknown. Access types are not live opening-status guarantees.
- 29/29 generated records passed the existing app's `parse_site` validation.
- All 22 distinct operator URLs used in the batch were fetched and cached without
  generic redirects. Full raw GIS responses and operator HTML/text are retained
  outside the repository.
- The 29 new centers are at least 47,669 m from the existing 33 circle centers;
  none overlaps an existing circle. Names and actual cave identities were also
  checked. Gap Cave's adjacent entrance and exit are represented once. The five
  Lake Mead tunnels are separate, explicitly named public trail features.
- 16/16 focused tests passed, including real source-schema quirks, restriction
  metadata, operator/GIS conflicts, duplicate records and missing review evidence.

## Primary datasets and their limitations

[Forest Service current public recreation GIS](https://apps.fs.usda.gov/fsgisx05/rest/services/wo_nfs_gtac/IVMRecreation/MapServer/0)
contains explicitly public visitor sites. A cave-name/activity query returned
34 records. Many were lakes, campgrounds or Cave Creek names rather than caves;
they were not promoted merely to increase the total. Operational status is not
reliable enough to override the visitor page: Boulder Cave and Oregon Lava River
Cave were marked OPEN in GIS but Closed on their current operator pages.

[Forest Service legacy recreation GIS](https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_RecreationOpportunities_01/MapServer/0)
also returned 34 matches. Its latitude/longitude fields are decimal strings, not
JSON numbers. Three public visitor sites missing from the newer name query were
retained from this layer only after checking their current operator pages.

[NPS public POIs](https://mapservices.nps.gov/arcgis/rest/services/NationalDatasets/NPS_Public_POIs_Geographic/FeatureServer/0)
returned 256 cave-name or cave/tunnel-type matches. Most were supporting facilities,
duplicate entrance/exit points or vehicle road tunnels. Each retained record has
`DATAACCESS=Unrestricted` and `PUBLICDISPLAY=Public Map Display`. This permission
to display a location does not establish permission to enter its cave.

[USGS states that GNIS cave entries are blocked from public access](https://www.usgs.gov/faqs/why-are-there-no-entries-caves-geographic-names-information-system-database).
Old GNIS mirrors were therefore not used to reconstruct that withheld inventory.

## Circle sizing

The six reported approaches are Layser Cave (0.25 mi), Toquima Cave (0.5 mi),
Boulder Cave (approximately 0.75 mi), Big Ice Cave (0.2 mi), Fulford Cave
(less than 1 mi, using 1 mi as the upper bound), and Sandia Man Cave (0.47 mi).
Each is centered on the published visitor starting area and adds the chosen
250 m allowance, rounded up to 50 m. The allowance has not been statistically
calibrated; source-point error is unknown.

Underground lengths, including Subway Cave's one-third-mile trail and Lakeview
Drive Tunnel's 1,200-foot passage, were not interpreted as surface approaches.
The 23 other records are honestly labeled visitor planning buffers. They are
not blurred-map reconstructions or probabilities that an entrance lies inside.

## Closure and seasonal evidence

| Site | Evidence used for Closed on the review date |
|---|---|
| Boulder Cave | [Current operator page](https://www.fs.usda.gov/r06/okanogan-wenatchee/recreation/boulder-cave-day-use-area) explicitly says Site Closed; advance timed tickets are required when operating. |
| Lava River Cave, Oregon | [Current operator page](https://www.fs.usda.gov/r06/deschutes/recreation/lava-river-cave-interpretive-site) says Site Closed; published 2026 operating season ended September 15. |
| Fulford Cave | [Operator page](https://www.fs.usda.gov/r02/whiteriver/recreation/fulford-cave-campground) explicitly closes the cave October 15–April 15 and requires a permit when open. |
| Boyden Cavern | [Operator page](https://www.fs.usda.gov/r05/sequoia/recreation/boyden-cavern) lists April 26–November 9 as the operating season. This is a seasonal-date classification; the generic Site Open banner conflicts with those dates. Check reopening directly. |
| Dewdrop Cave and Indian Tunnel | [NPS current conditions](https://www.nps.gov/crmo/planyourvisit/conditions.htm), updated November 18, 2026, explicitly lists both caves as closed. |

Subway Cave is **Unknown** because its page says Site Open while also listing
April–October use. Gap Cave retains **Tour** and Skylight Cave **Trail**, with
current opening expressly unconfirmed: the NPS overview mentions winter closures
without specific dates. Typical seasons alone were not converted into current
closures for those sites.

Mossy Cave, Russell Cave and Natchez Trace Cave Spring are viewing areas; their
attached summaries explicitly prohibit entering the cave/shelter. Onyx Cave
retains its permit, release and arranged-key requirements.

## Reproducibility and actual failures

The offline builder is `scripts/terra_us_map_circles.py`; tests are
`tests/test_terra_us_map_circles.py`. It requires an explicit allowlisted review
manifest; raw point records cannot be promoted wholesale. It rejects changed
names, restricted NPS metadata, unchosen buffers, nonfinite coordinates,
underground lengths, duplicate records and conflicts with explicit closures.
It writes candidate JSON and an audit, without contacting or mutating the app.

Evidence is under workspace `work/terra-hundreds-20261128/us/`:
`reviewed-inputs.json`, `reviewed-us-circles.json`, `reviewed-us-audit.json`,
`validation.json`, `nearest-existing.json`, `pages-index.json` and
`evidence-sha256.json`, plus original GIS JSON and cached HTML/text. Retrieval
and human-style evidence review occurred November 28, 2026. This is a snapshot,
not a live access feed. Exact GIS query URLs are retained alongside each response.

37 operator-page URLs were attempted; six returned HTTP 404. Failed legacy or
guessed URLs for Spring Cave, Craters caving, Mammoth surface activities,
Cumberland cave tours, Natchez Cave Spring and Lake Mead hiking were not treated
as valid evidence. Working official replacements were found for the selected
sites. Two old Forest Service links redirected to generic recreation pages;
those redirects were excluded from the 22 operator sources in this batch.

No new service, production data change, account or paid commitment was made.
