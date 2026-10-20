# Open underground-place sources for the Terra catalog (2026-10-20)

Founder decision (2026-10-20): import exact pins from open sources (Wikidata, NPS, OpenStreetMap incl. wild cave
entrances, USGS mines, plus other open datasets). Do not scrape sites whose terms forbid copying (e.g. urbexology.com),
forums, caving-club or state cave-survey inventories, or anything behind a login. Every record keeps provenance:
source, source record URL/ID, license, attribution and retrieval date (`catalog` columns `source`, `source_url`, `id`,
`license`, `attribution`, `retrieved`).

Code: `apps/public_explore/catalog.py` (store + API), `apps/public_explore/catalog_import.py` (importers / CLI),
tests in `apps/public_explore/test_catalog.py`. The catalog is a rebuildable SQLite file
`<data dir>/catalog.sqlite3`; raw downloads are cached gzip-compressed in `<data dir>/catalog-raw/` (never in git).

```sh
TERRA_DATA=~/.terra-local-data ~/.venvs/terra-public/bin/python apps/public_explore/catalog_import.py --source all
#   --source wikidata|nps|osm|mrds|usmin|brgm|nrcan|vic|gsi (comma list ok)   --region us|europe|world|W,S,E,N
#   --refresh (re-download)   --osm-backend qlever|overpass   --osm-step 90 (Overpass tile size, degrees)
```

## Sources

Counts are the rows imported on 2026-10-20 after filtering (see "Imported" below for per-type numbers).

| Source | What we take | License | Attribution text (shown by `/api/catalog/sources`) | Raw size / count | Method | Included? |
|---|---|---|---|---|---|---|
| [Wikidata](https://www.wikidata.org/) | Items with coordinates (P625) that are instances (incl. subclasses) of cave Q35509 (show cave Q2232001, lava tube Q27919, ice cave Q1317637…), mine Q820477 minus quarry/surface/opencast classes, adit Q58917, mine shaft Q556186, catacombs Q172896, souterrain Q137937, underground city Q1348073, hypogeum Q665247, deep bunker Q27678942, air-raid shelter Q389959, cistern Q838858, qanat Q459297, and tunnels with state of use (P5817) decommissioned/abandoned/closed | [CC0 1.0](https://www.wikidata.org/wiki/Wikidata:Copyright) | Wikidata (CC0) | ~72k items | SPARQL on [QLever Wikidata](https://qlever.dev/wikidata) (fast, same CC0 data); fallback query.wikidata.org, which on 2026-10-20 was rate-limiting to 1 req/min during an outage | Yes |
| [NPS public POIs](https://mapservices.nps.gov/arcgis/rest/services/NationalDatasets/NPS_Public_POIs_Geographic/FeatureServer/0) | POITYPE Cave Entrance, Cave, Tunnel, Mine, Historic Mine, Bunker, Quarry (Mine) | U.S. Government work, public domain (17 U.S.C. §105; [NPS disclaimer](https://www.nps.gov/aboutus/disclaimer.htm)); no explicit license on the layer | U.S. National Park Service | 80 | ArcGIS FeatureServer query, no key. developer.nps.gov needs a key (DEMO_KEY = 10 req/h) and has few coordinates for underground features, so not used | Yes |
| [OpenStreetMap](https://www.openstreetmap.org/copyright) | `natural=cave_entrance` (taginfo 73k); `man_made=adit` (23k), `man_made=mineshaft` (19k), `historic=mine` (14k), `historic=mine_shaft` (11k), `historic=mine_adit`, `disused:`/`abandoned:man_made=adit|mineshaft`; `military=bunker`+`location=underground` (3.7k); ways `railway=abandoned|disused`+`tunnel=yes` | [ODbL 1.0](https://opendatacommons.org/licenses/odbl/) (share-alike for derived databases) | © OpenStreetMap contributors (ODbL) | see Imported | [QLever OSM-planet](https://qlever.dev/osm-planet) SPARQL, one query per tag selector (13 requests; default). Alternative: [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API), one combined query per 90° tile (8 requests, within the usage policy), which was overloaded on 2026-10-20. `historic=catacomb(s)`/`tunnel=catacomb` have ~1 use; `bunker_type=underground` 1 use — not worth querying | Yes |
| [USGS MRDS](https://mrdata.usgs.gov/mrds/) | Sites with `oper_type` Underground / Surface-Underground or underground `work_type`, plus Producer/Past Producer with unknown operation type. Skips occurrences, surface-only, placer, wells, plants | Public domain (USGS; `mrds.met` Use_Constraints: none) | U.S. Geological Survey, Mineral Resources Data System | mrds-csv.zip 25.8 MB, 304,632 rows (266,599 US); frozen 2022-08-23 | Bulk CSV zip | Yes |
| [USGS USMIN topo mine symbols](https://www.sciencebase.gov/catalog/item/64dfc0efd34e5f6cd553c265) (consolidated release 2025, doi:10.5066/P9TAALR6) | Point symbols `Ftr_Type` Adit (76k), Mine Shaft (40k), Air Shaft, Mine, Glory Hole. Skips prospect pits, gravel pits, quarries. Note: USGS coded "cave entrance" symbols as Adit too | Public domain (USGS) | U.S. Geological Survey, USMIN Mineral Deposit Database | 474,634 points total | [ArcGIS FeatureServer](https://services.arcgis.com/v01gqwM5QqNysAAi/ArcGIS/rest/services/USGS_TopoMineSymbols_Consolidated/FeatureServer/1) paged 2000/req (avoids the 150–400 MB GDB/shapefile downloads) | Yes |
| [BRGM BD Cavités](https://www.georisques.gouv.fr/donnees/bases-de-donnees/inventaire-des-cavites-souterraines) (France) | Public (`confidentialite=public`) cavities with a real position (commune-centroid placeholders dropped): natural caves, underground quarries, galleries, civil/military works, cellars, shafts | [Licence Ouverte / Etalab 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/) | BRGM – BD Cavités, Géorisques (Licence Ouverte 2.0) | ~168k nationally | Per-department CSV `georisques.gouv.fr/webappReport/ws/cavites/departements/{dept}/fiches.csv`; Lambert II étendu → WGS84 in code (checked against the Géorisques API to 1e-7°) | Yes |
| [NRCan Orphaned and Abandoned Mines](https://ftp.maps.canada.ca/pub/nrcan_rncan/Mining-industry_Industrie-miniere/oam/) (Canada) | All 8,771 sites (ON, BC, NS, SK, YT, QC, NL, NU) | [Open Government Licence – Canada](https://open.canada.ca/en/open-government-licence-canada) | Contains information licensed under the Open Government Licence – Canada | 1.9 MB CSV | Bulk CSV | Yes |
| [Victoria Historical Mining Activity – shafts](https://discover.data.vic.gov.au/) (Australia) | 29,246 historical shafts | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | © State of Victoria (DEECA), CC BY 4.0 | WFS GeoJSON | `opendata.maps.vic.gov.au/geoserver/wfs` (typeNames `open-data-platform:shaft`) | Yes |
| [GSI Karst Landforms](https://gsi.geodata.gov.ie/server/rest/services/Groundwater/IE_GSI_Karst_Datasets_40K_IE32_ITM/MapServer/0) (Ireland) | `KARST_TYPE=Cave` (684) | [CC BY 4.0](https://www.gsi.ie/) | Geological Survey Ireland, Karst Landforms database, CC BY 4.0 | 684 | ArcGIS REST; ITM → WGS84 in code | Yes |
| Ontario AMIS | Abandoned mines | "King's Printer for Ontario" (copyright), not OGL | — | — | — | No: not openly licensed; most sites are in NRCan OAM anyway |
| BC MINFILE | Mineral occurrences | Catalogue lists "Access Only" | — | — | — | No: not openly licensed |
| UK Coal Authority mine entries | Shafts/adits | OGL v3 | — | — | Only WMTS/tiles published | No: no open vector download found; ask the Mining Remediation Authority |
| WA Abandoned Mines (DMIRS) | Abandoned mine features | CC BY 4.0 (data.wa.gov.au) | — | — | DASC portal only | Not yet: no direct download URL confirmed |
| Geoscience Australia OZMIN | Mines | CC BY 3.0 AU | — | 122 KB 2013 extract | — | No: stale, tiny |
| Slovenian / Swiss / Czech cave cadastres | Caves | — | — | — | — | No: cave-survey inventories are excluded by the founder decision (and mostly login-gated) |

## Type, access and duplicates

- `type` uses the app's TYPES: Cave, Lava tube, Tunnel, Catacomb, Mine, Heritage site, Other (no source maps to Storm
  drain). `kind` keeps the finer source class, e.g. `show cave`, `cave entrance`, `adit`, `mineshaft`,
  `underground bunker (air raid shelter)`, `abandoned railway tunnel`, `underground quarry`, `cistern`.
- `access`: Wikidata show cave / show mine → Tour; OSM `access=no` → Closed, `private`/`customers`/`destination` →
  Permission, `permit` → Permit; OSM cave entrance with `fee=yes` + `tourism=attraction` → Tour; NPS
  `OPENTOPUBLIC=No` → Closed; BRGM filled/destroyed cavities and reclaimed Victorian shafts → Closed; otherwise Unknown.
  Being in the catalog never means entry is legal or safe; the adopted place carries that rule text.
- Descriptions are copied from source fields only (Wikidata English description, OSM `description`, MRDS
  status/commodities, USMIN symbol + map name, etc.). Unnamed features display their kind ("Adit").
- Dedupe: a named record within 100 m of a higher-priority record with a similar normalised name (generic words like
  cave/mine/grotte removed) is hidden (`dup_of`) and listed in the winner's `extra.same_as`. Priority: Wikidata, NPS,
  BRGM, OSM, MRDS, USMIN, NRCan, Victoria, GSI.

## API

- `GET /api/catalog?bbox=w,s,e,n&zoom=Z&types=Cave,Mine` → `{items:[{id,name,type,kind,lat,lng,access,source,place_id}]}`
  (≤1500) or, when more than 1500 match, `{clusters:[{lat,lng,count}], total}` (precomputed grid for zoom ≤7, live
  R*Tree grid above). `q=text` → top 50 FTS5 name matches anywhere. Anonymous; malformed bbox/zoom/types → 422.
- `GET /api/catalog/{id}` → full record with license, attribution, retrieved date and source link.
- `POST /api/catalog/{id}/adopt` (signed in) → idempotently creates an owner-less public place (id `cat_<hash>`) so
  saves, notes and uploads work; audit action `adopt`.
- `GET /api/catalog/sources` → per-source license, attribution, homepage, counts by type (for the attribution panel).

## Imported (2026-10-20, ~/.terra-local-data/catalog.sqlite3)

645,375 visible places (675,614 rows; 30,239 cross-source duplicates hidden). Catalog file 406 MB; raw cache 45 MB
(gzip). Download + import time: about 10 minutes in total (BRGM 150 s, OSM 83 s, Wikidata 70 s, USMIN 68 s, rest
< 20 s each) plus ~85 s finalize (R*Tree, dedupe, FTS5, cluster grids).

| Source | Visible | By type | Hidden as duplicates |
|---|---|---|---|
| BRGM BD Cavités | 175,533 | Cave 72,830 · Other 68,604 (undetermined 25.6k, cellars 18.6k, civil 17.5k, military 6.7k) · Mine 33,705 (underground quarries) · Tunnel 394 | 268 |
| OpenStreetMap | 142,155 | Cave 68,003 · Mine 61,658 · Tunnel 8,845 (abandoned/disused rail tunnels) · Other 3,649 (underground bunkers) | 8,761 |
| USGS MRDS | 108,733 | Mine | 12,595 |
| USGS USMIN | 108,574 | Mine (adits, shafts, air shafts) | 8,412 |
| Wikidata | 71,802 | Mine 51,888 · Cave 14,732 · Other 4,296 (cisterns, shelters) · Heritage 385 · Tunnel 359 · Catacomb 95 · Lava tube 47 | — |
| Victoria shafts | 29,126 | Mine | 120 |
| NRCan OAM | 8,718 | Mine | 53 |
| GSI karst caves | 658 | Cave | 26 |
| NPS POIs | 76 | Tunnel 52 · Cave 13 · Other 7 · Mine 4 | 4 |

Notes from the run:
- Overpass (overpass-api.de) was overloaded on 2026-10-20 (502/504 on every tile, and its status page says the public
  endpoint is for human-operated tools). OSM was imported through QLever's OSM-planet SPARQL endpoint instead (same ODbL
  data, planet-wide, ~3 s per tag query). Server-side `geof:centroid` made queries time out, so centroids are computed
  locally from WKT. Overpass remains available with `--osm-backend overpass` (tiles split automatically when the server
  reports a timeout).
- query.wikidata.org was rate-limiting to 1 request/minute (outage rule), so Wikidata came from QLever's Wikidata mirror.
- MRDS is world-wide (304k sites, frozen 2022); we keep only underground or producing sites. USMIN "Adit" points
  include some cave entrances (USGS symbol coding).
- OSM `historic=mine` includes some surface mining areas; they are kept as `kind=historic mine`.
- Quality caveat: these are open datasets with varying positional accuracy (MRDS especially). Nothing here says a site
  is open, safe or legal to enter.
