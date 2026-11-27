# Terra catalogue refresh — 27 November 2026

## Result

Rebuilt the existing public catalogue from four structured open-data sources in an isolated VPS directory. The previously deployed catalogue contained **0 records**. No account records, uploads, private mapping data or production data were changed by the collection job. Deployment is handled separately by the release task.

The source import completed successfully in **259 seconds**, from 22:55:59 to 23:00:18 UTC. All four sources succeeded. This was a bounded one-time refresh, not a continuously running internet scraper. It reused Bohdan’s importer and source attribution model.

The finalized snapshot contains **555,009 source records**, with **540,016 visible records** after merging **14,993 named cross-source duplicates** within the existing 100-metre matching rule. This is not a count of confirmed caves.

| Source | Imported unique rows | Visible rows | Source and licence |
| --- | ---: | ---: | --- |
| Wikidata | 70,539 | 70,539 | [Wikidata](https://www.wikidata.org/) through the QLever mirror; [CC0](https://www.wikidata.org/wiki/Wikidata:Copyright) |
| OpenStreetMap | 367,404 | 360,036 | [OpenStreetMap](https://www.openstreetmap.org/); [ODbL 1.0](https://www.openstreetmap.org/copyright) |
| USGS USMIN | 116,986 | 109,365 | [USMIN topographic mine symbols, layer 1](https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/USGS_TopoMineSymbols_Consolidated/FeatureServer/1); [USGS public-domain attribution](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits) |
| National Park Service | 80 | 76 | [NPS Public POIs, layer 0](https://mapservices.nps.gov/arcgis/rest/services/NationalDatasets/NPS_Public_POIs_Geographic/FeatureServer/0); [U.S. Government work/public-domain notice](https://www.nps.gov/aboutus/disclaimer.htm) |

The Wikidata importer logged 70,713 upserts across overlapping class queries; these represent 70,539 unique source IDs. Record-level original URLs, IDs, attribution, licence and retrieval date remain attached to every catalogue row.

## What is on the map

| Visible type | Count |
| --- | ---: |
| Cave | 84,258 |
| Lava tube | 48 |
| Catacomb | 95 |
| Tunnel | 9,331 |
| Mine | 223,028 |
| Heritage site | 68,820 |
| Other | 154,436 |

The existing OSM importer also includes named ruins, waterfalls, natural arches, swimming areas, kilns and bunkers. USMIN mine/adit/shaft symbols are historical map evidence; an adit symbol can represent a mine opening or a cave entrance. These records are not field confirmations or evidence of current entry conditions.

Visible access labels: **4,960 Closed; 2,705 Permission; 656 Permit; 675 Tour; 531,020 Unknown**. Unknown remains unknown. Inclusion on a public map does not establish permission to enter.

## Validation and limits

- SQLite integrity check: **ok**.
- Invalid or missing coordinates: **0** of 555,009 rows.
- Missing original source URLs: **0**; missing licence values: **0**.
- Spatial index: **540,016** rows, matching the visible catalogue.
- Search, cluster and featured indexes finalized; **175,681** cluster cells and **210,968** featured rows.
- Eight original source links were checked, two per source selected by source ID: **8/8 returned HTTP 200**. This is a small availability check, not verification of every link or location.
- Retrieval date is **2026-11-27**. It is not the date the underlying map or location was surveyed.
- Coordinates are supplied by the original sources. Source geometry centroids and rounded storage coordinates do not establish entrance precision. No uncertainty circles were fabricated for these records. Historical map scale, survey age, source accuracy and field verification remain separate questions.
- Approximate search circles from online clues are a separate workflow; this refresh does not turn unlocated PDFs or vague descriptions into invented coordinates.

## Performance repair

On the VPS SQLite version, the original deduplication query selected the source index first and scanned candidate records before applying the spatial bounds. Read-only `EXPLAIN QUERY PLAN` confirmed that plan. The first full snapshot build was stopped without changing the source catalogue or live app.

Forcing the spatial table first with `CROSS JOIN` preserved the matching logic and produced the bounded spatial-index/primary-key lookup plan. The repaired full snapshot finalized and passed validation in **92.7 seconds**, completing at **23:07:17 UTC**, with a **541.9 MiB** memory peak. A subsequent five-case check on real cave records produced identical results for both query forms. After final optimization both forms were fast; that small check is not an independent end-to-end speed benchmark.

## Rebuild and release evidence

Candidate root on the authorized VPS: `/home/tradingbot/.local/share/terra-catalog-20261127/`.

Installable, finalized snapshot: `snapshot-3/catalog.sqlite3` (**282 MiB**). SHA-256: `9737c71d6360e8631dcb9ba51a36a87ef2c1345b99def1feb05c2ec55a990d89`.

The snapshot used SQLite’s backup API rather than copying a database with a live journal. Collection and finalization ran as bounded user services, separate from the running app. Both completed successfully; no collection job remains running.

Local evidence is retained under `work/terra-simple-map-20261127/`: `catalog.manifest.json`, `import-current.log`, `finalize-current.log`, `source-links.json` and `dedupe-benchmark.json`. The raw source cache and full database remain outside public commits. No new paid service was used.
