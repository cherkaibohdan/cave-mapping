# Geological inventory search circles — 28 November 2026

829 source-linked cave planning areas were generated from 21,564 downloaded
inventory rows. This adds no new page or map control. This file contains no cave
coordinates. The reviewed public payload is included in the combined source batch;
raw evidence stays outside the repository in the adjacent `terra-hundreds-20261128` working directory. No account database was
opened or modified by this builder.

## Included records

| Source | Examined | Included | Geographic coverage | Location basis |
|---|---:|---:|---|---|
| Geological Survey Ireland Karst Landforms | 684 cave records | 588 | 21 counties, including Northern Ireland records held by GSI | Explicit `XYACCURACY`: 10, 20, 50, 100 or 200 metres |
| BRGM / Géorisques BD Cavités | 20,880 cavity records in five department files | 241 | Ardèche 62, Aveyron 28, Doubs 148, Lot 3 | Public natural cavities with positive `precisionXY` of at least 250 metres and non-centroid positioning |

Dordogne was examined but supplies no qualifying non-centroid record with
precision of at least 250 metres. It contributes no circles. Distinct record IDs
sharing a rounded coordinate remain distinct source records: 15 additional records
share a centre with another record. The map can group those centres without
discarding source evidence. All 829 records retain **Unknown** access: public
publication of an inventory does not establish entry permission.

GSI reports 483 cave positions within 20 m, 65 within 50 m, 29 within 10 m,
7 within 200 m and 4 within 100 m. Its remaining 96 cave records have unknown
accuracy and were excluded. For these 588 GSI records the 250 m public circle is
Terra's chosen planning floor, explicitly identified as such in each circle's
method. It is not portrayed as the source's error or a confidence interval.

BRGM circles use the reported precision, rounded upwards to 50 m. Their radii
range from 250 m to 8 km. The French type `cave` means cellar and is excluded;
only `naturelle` is treated as a natural cave. Commune-centroid placeholders,
unknown/zero precision and non-public rows are excluded. Historical record dates
are retained rather than presented as recent field observations.

## Primary sources and reuse terms

- [GSI layer metadata](https://gsi.geodata.gov.ie/server/rest/services/Groundwater/IE_GSI_Karst_Datasets_40K_IE32_ITM/MapServer/0)
  documents the fields and warns that the inventory is incomplete. Source links
  query each individual agency record by `OBJECTID`.
- [GSI official item metadata and licence](https://www.arcgis.com/sharing/rest/content/items/b945bec49b9f4a30b3288a341e312c8c?f=pjson)
  explicitly supplies CC BY 4.0 terms and its required attribution. The attribution
  is attached to every GSI circle through the dataset source link.
- [Géorisques cave data](https://www.georisques.gouv.fr/risques/cavites-souterraines/donnees)
  provides department downloads. Every BRGM circle links both to its individual
  official report and the department CSV, with the exact `numCavite` locator.
- [Géorisques reuse conditions](https://www.georisques.gouv.fr/cgu) explicitly
  apply Licence Ouverte 2.0 to downloaded public data, require attribution and
  update date, and warn about omissions and inaccuracies. Each circle preserves
  BRGM/Géorisques attribution, record update date and retrieval date.

The raw CSV exports contain administrative columns that are not copied into the
public payload. Public excerpts contain precision, positioning, coordinate-source
type, status and attribution, not staff contact fields or arbitrary comments.

## Evidence and checks

- 12 of 12 focused safeguard tests passed. Cases include unknown versus zero,
  confidentiality, commune centroids, French cellar classification, known closed
  status, malformed coordinates, encoding, cache integrity and distinct source
  IDs at one centre.
- All 829 generated documents passed the actual application's `parse_site`;
  there are 829 unique source IDs and names, with 1,899 attached source links.
- All 829 coordinate conversions were compared with independent PROJ 9.5.1
  through an isolated pyproj 3.7.2 checker. Maximum coordinate difference was
  0.0068 m for GSI (588 rows) and 0.0081 m for BRGM (241 rows). This checks the
  software conversion, not the physical accuracy of the original inventory.
- Four live BRGM individual reports, one per included department, returned
  HTTP 200 with the exact record ID. Their displayed precision values matched
  the CSV/circle values: 500, 500, 1,000 and 500 m.
- Three GSI record queries returned the expected IDs and accuracy fields. The
  service omitted geometry even when requested, so it was not usable as an
  independent projection reference; the independent PROJ comparison was used.
- Raw responses have SHA-256 receipts and retrieval timestamps. The manifest
  records one inclusion/exclusion outcome for all 21,564 examined rows.

Private working artifacts: `inventory-circles.json`,
`inventory-circles.manifest.json`, `inventory-validation.json`,
`inventory-projection-validation.json`, `inventory-source-report-checks.json`
and the `inventories` evidence directory. The projection checker is an isolated
validation dependency outside the project; it was not added to production.

## Limits and release handoff

These are sourced planning areas, not newly discovered or field-confirmed caves.
Neither source establishes current access, rigging, route safety or entrance
condition. No ropes, permits or access status were guessed. Source IDs are stable
but source facts can change. Existing independently verified permit/closed rules
must continue to take precedence when joining these areas to existing places.

The builder writes files only. Publication still uses Terra's existing reviewed
import workflow and a separate release review. No private ranch/user dataset,
paid service or destructive production operation was used.
