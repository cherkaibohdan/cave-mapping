# Lazio source-circle batch — 2026-11-28

Prepared **2,149 distinct named natural-cavity records** from Regione Lazio's official, openly licensed register. They occupy **1,637 published 250 m square cells**. **820 records share 308 cells**; these remain separate source records with their own links, rather than being merged or mistaken for exact entrance coordinates. Distinct catalogue IDs are not independent confirmation of distinct physical caves. No records were published by this adapter.

## Source and reuse evidence

- [Regione Lazio catalogue](https://dati.lazio.it/it/dataset/catasto-delle-cavita-naturali-del-lazio): explicitly describes the register as aggregated into 250 m squares; compiled by Federazione Speleologica del Lazio under regional legislation. The source data is dated **2021**, even though distribution metadata was updated in 2026.
- [Official GIS dataset 57](https://geoportale.regione.lazio.it/catalogue/#/dataset/57): source layer `geonode:catasto_delle_cavita_naturali`, native **ETRS89 / UTM 33N, EPSG:25833**. The full public WFS response reported and returned **2,149** features on 2026-11-28.
- [Italian national catalogue](https://www.dati.gov.it/node/view-dataset/dataset?id=e51bd6c2-97d7-411b-a3b1-c9590d187145): explicitly identifies the SHP distribution as **CC BY 4.0**, linking [the license](https://creativecommons.org/licenses/by/4.0/). Regione Lazio's CKAN metadata also gives resource license URI `https://w3id.org/italia/controlled-vocabulary/licences/A21_CCBY40`. Its ordinary catalogue page says no license found, and GeoNode says not specified; the two machine/human national distribution records resolve that display inconsistency.
- Each record retains attribution to **Regione Lazio / Federazione Speleologica del Lazio**, the license, and a notice that cells were converted to circles. It links to a public WFS request returning that one original feature, the regional catalogue, and the national reuse record. No surveys, photographs, narrative descriptions or rope advice were copied.

## What the circles mean

Every source polygon was checked to be one closed, axis-aligned **250 × 250 m square** without holes. The center of that square is converted with pyproj from EPSG:25833 to WGS84. The square's center-to-corner distance is **176.7767 m** in native coordinates; the published circle uses the existing **250 m public planning floor**. This extra space is a display/planning choice, **not measured entrance accuracy or statistical confidence**. Other source error is unknown. The adapter rejects input in an undeclared/different datum and incomplete WFS exports.

The source's `id` identifies a generalized cell and is shared by several caves; `NumCatFsl` uniquely identifies a cave. The adapter deduplicates identical cave records, rejects conflicting repetitions, and retains distinct caves sharing one cell. A name mentioning a quarry or mine is not automatically classified as artificial: the source is specifically the natural-cavity register and supplies no separate artificial-cavity category.

**Access is Unknown for all 2,149 records.** This register does not supply current permission, closure or permit arrangements. Every summary says to check with the landowner or area manager. No open access or permit URL was invented. There is no claim of field inspection, current accessibility, or confirmed entrance position.

## Verification and exclusions

- **38/38 adapter tests passed**; combined with the existing source-circle helper, **56/56 passed**. Tests cover shared cells, exact duplicates, conflicting cave/source identifiers, wrong datums, incomplete responses, malformed polygons, bad coordinates and invalid planning floors.
- **2,149/2,149 payloads** pass the current app's own site parser.
- **2,149/2,149 derived centers** lie inside the corresponding polygons' bounding boxes in a separately requested geographic WFS export.
- All **10,745 source-ring vertices** (five per closed square) are inside their circles. Maximum WGS84 center-to-corner distance: **176.84 m**, below 250 m.
- **3/3 independently fetched record URLs** (first, middle and last bulk features: LA1289, LA551, LA2181) return exactly one feature matching the bulk data. These unfamiliar cases exercise the same parser; no cave-name rules are used.
- **0 exclusions** in the real batch: no missing names, missing catalogue IDs, unsupported geometry, conflicting catalogue identifiers, or cell-identifier/geometry conflicts. All **2,149 catalogue identifiers and WFS feature identifiers are unique**.

These are source consistency and software checks. The two WFS projections share one provider; their agreement is **not independent field validation**.

## Artifacts

Code: `scripts/terra_registry_circles.py`; tests: `tests/test_terra_registry_circles.py`.

Outside Git, under `work/terra-hundreds-20261128/registry/`:

- `lazio-app-ready.json`: 2,149 ordinary app payloads. SHA-256 `29751fd67653180200243c6caba1864110905623c9328f97ba701cea41254a7a`.
- `lazio-audit.json`: all native cell bounds, identifiers, source properties, sharing counts, uncertainty methods and exclusions.
- `lazio-verification.json`: actual app-parser/conversion/link results, cached-source URLs, byte sizes, timestamps and SHA-256 receipts.
- `lazio-source-extracts.json`: representative raw public records; both full WFS exports and official license metadata remain cached beside it.
- `verify_lazio_batch.py`: reproducible checks against the actual saved exports and current app parser. Optional pyproj is available in `work/terra-handoff-20261115/.raw-detector-optional`.

## Other sources searched

[CNCC](https://cncc.org.uk/caving/) advertises 436 northern UK caves with useful access details, but its [explicit terms](https://cncc.org.uk/legal/website-terms.php) do not grant public database reuse. It was not bulk imported. Mendip registry likewise supplies no suitable bulk-publication license on its database page.

[Friuli Venezia Giulia's official download page](https://catastogrotte.regione.fvg.it/pagina/15/download-dati) offers a public GeoJSON export: **9,695 entrances belonging to 8,834 catalogue caves**, including 250 destroyed and 444 unlocatable entrance flags. Its [data policy](https://catastogrotte.regione.fvg.it/pagina/91/usodati) provides IODL 2.0 for structured data with author/regional attribution. It was cached for later work, **not promoted into this circle batch**: the export's coordinate precision does not quantify location uncertainty. Lazio's expressly generalized cells provide stronger evidence for the requested search-circle workflow.
