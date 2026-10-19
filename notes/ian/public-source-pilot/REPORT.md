# Source collection checkpoint — 2026-10-19

Two bounded batches checked **94 explicit government source URLs**. **93 source documents were retained**, including **39 distinct PDF files** (164,418,156 bytes, about 157 MiB). They link to **18 managed visitor-site groups**, including **12 new candidate groups** beyond the current six seeds. These are information records and files; **zero new locations were published**. Counts do not represent 93 caves, verified entrances, or 39 surveyed cave plans.

The separate NPS map-catalogue discovery checked 17 park queries, with 47 item records returned. Thirty-eight PDFs had explicit item-level public-domain statements and listed sizes below 20 MiB; nine were deferred by the size limit. Actual retrieval found one selected asset larger than its metadata claimed and refused it. Thirty-seven catalogue PDFs, an NPS accessible-visitor map and a USGS regional karst report were retained. Each file has a SHA-256 hash, original URL, publisher, retrieval time and reuse terms. Publication dates remain unknown where the source does not provide them.

The first batch exposed six broken visitor/file links and nine reference IDs incompatible with the collector's ID format. The second batch used recovered primary links and corrected IDs, reused 73 existing snapshots, and retained 20 additional documents. The only remaining retrieval failure is the oversized Mammoth Cave park-map asset. It is recorded in both the checkpoint and source manifest. No access-control or robots restriction was bypassed. No intentionally restricted source was tested to manufacture a reject count.

## Pin audit

All six live catalogue markers were manually estimated to 0.1 degree, with **zero public underground geometry features**. Five official numeric visitor-access references were recovered and text-matched against the retained sources. These are visitor facilities, not measured cave entrances. Their reported positional accuracy remains unknown. Decimal or DMS formatting is retained without converting rounding precision into an accuracy radius.

| Place | Old regional pin offset to official visitor reference | Reference |
|---|---:|---|
| Mammoth Cave | 1,454 m | [NPS visitor-center directions](https://www.nps.gov/maca/planyourvisit/directions.htm) |
| Carlsbad Caverns | 5,181 m | [NPS directions, WGS 1984](https://www.nps.gov/cave/planyourvisit/directions.htm) |
| Jewel Cave | 4,064 m | [NPS directions](https://www.nps.gov/jeca/planyourvisit/directions.htm) |
| Wind Cave | 5,214 m | [NPS visitor-center directions](https://www.nps.gov/wica/planyourvisit/directions.htm) |
| Natural Tunnel | 3,456 m | [Virginia DCR park reference](https://www.dcr.virginia.gov/state-parks/natural-tunnel) |
| Staple Bend | Unknown; no authoritative numeric trailhead reference recovered | [NPS trailhead](https://www.nps.gov/places/staple-bend-tunnel-trailhead.htm) |

Offsets compare two positions; they are not independently measured GPS errors. **Zero coordinates have been independently field verified.** The Staple Bend [NPS history/access page](https://www.nps.gov/alpo/learn/historyculture/staplebend.htm), updated October 12, reports the interior closed after rockfall while the approach trail remains open with a bypass.

## Map uncertainty pilot

Three unfamiliar retained PDFs were inspected: Lava Beds Cave Loop, Mammoth visitor-center detail, and the Oregon Caves profile. Cave Loop has a north arrow and quarter-mile/kilometer scale but no geospatial PDF dictionary. Mammoth has a geospatial viewport with four published page/geographic control pairs and a declared projected reference system. Oregon's illustration is a cave profile with elevation labels, rather than a horizontal geographic map.

These need different treatment: preserve available geospatial controls; georeference a plan map against defensible independent controls where possible; keep profiles as linked illustrations. The pilot generates **no invented search circles**. Source cartographic error, georeferencing error, rounding, reported accuracy, deliberate obscuring and unknown position remain distinct. Where accuracy or suitable controls are absent, they stay unknown. Future field observations belong in separate proposed corrections with observer/date/method/source; the original source position must remain retained. `place-proposals.json` records this policy and keeps new candidates unpublished.

## Reuse and expansion

- NPS/Harpers Ferry Center map items include explicit public-domain notices in `catalogue-evidence/`. The [NPS map terms](https://www.nps.gov/subjects/gisandmapping/data-sources-and-accuracy.htm) explain their generalized cartography. The [NPS disclaimer](https://www.nps.gov/aboutus/disclaimer.htm) excludes third-party works and protected marks from the general government-work rule. No agency logos are used as Terra branding.
- The USGS report is retained as regional geology, under [USGS original-work terms](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits); inspect any separately credited figures before republication. The current map layers have not been replaced.
- Virginia DCR is used for factual visitor-coordinate attribution. Its text/images have not been cleared for republication; the manifest marks this separately.
- Earlier project source preferences included GrottoCenter, Gaia, AllTrails and later SCCI permit links. GrottoCenter's [license change](https://blog-en.grottocenter.org/2013/07/new-license-for-grottocenter.html) and [sensitivity policy](https://blog-en.grottocenter.org/2022/09/protection-of-sensitive-caves-on.html) warrant further item-level/current-terms review; no bulk cave inventory was copied. Gaia/AllTrails are not reusable location feeds merely because their websites are accessible. SCCI integration remains deferred as Ian requested.

An open PDF is not permission to visit every feature it labels. For example, the new Round Spring source explicitly reports closure for the 2026 season, Pinnacles distinguishes open/closed cave sections, and Craters requires an in-person permit. These candidates still require access and sensitivity review. Private-property entrances, obscured records and Ian's private cave data were not collected. No messages, purchases, ad spend or bulk publication occurred.

## Retained outputs and next batch

`sources.json`, `coordinate-audit.json`, `place-proposals.json`, `collection-summary.json` and `batch-checkpoints/` are the portable checkpoint. `catalogue-evidence/` preserves the exact public map-query responses and item-level rights. The tested `collect.py` can resume explicit batches, reusing verified hashes; it cannot write to Terra's database. Raw response bytes and the browseable PDF library are retained in Ian's local workspace outside this Git checkout. No indefinite process or recurring schedule was created.

The highest-value next batch is to review the 12 staged managed-site groups into a small permission-cleared visitor catalogue, with official permit/access links. Do not turn general park-map labels into entrance pins or delay the stable class demo for broad ingestion.
