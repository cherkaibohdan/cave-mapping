# Private raw-return evidence

Discover offers an opt-in workbench for precomputed airborne LiDAR point samples. The existing DEM scan stays in Discover. Terra plots a plan view and perpendicular slices directly in the browser. Coordinates and samples are available only to the account that imported them. The workbench does not request map tiles or send coordinates to external services.

## Prepare Terra JSON v1

Use the included [synthetic example](../apps/public_explore/raw_evidence_static/raw-evidence.json) as the concrete format. Import accepts a JSON document up to 512 KB with up to 80 sites and 240 samples per site. Each account can keep 20 batches. Retrying an identical import reopens its existing review. Different amounts of sample filtering or downsampling should receive distinct run IDs and a named processor/version.

| Field | Meaning |
|---|---|
| `schema_version` | Integer 1. |
| `source` | Dataset, run ID, processor/version, `precomputed` or `synthetic`, original EPSG code, horizontal and vertical units, vertical datum, named reference surface. Optional acquisition date and tile IDs. Unit options are `m`, `ft`, and `us_survey_ft`. State what the source actually provides. |
| `sites` | Ordered source result list. Each item has a unique ID, WGS84 latitude/longitude, explicit stage, optional original XY pair, optional original rating text and source score plus its meaning. WGS84 is supplied by the exporter. Terra does not convert or verify the original CRS against the waypoint here. |
| Site `stage` | `raw`, `dem_raw`, `c_scan`, `clump`, or `reference`. Use `reference` for manual/known pins, including references the detector missed. |
| Site `letter` | A is a deep return with a rim or multiple deep points. B is a single deep return. C is a shallow, well-defined depression with multiple points. S is a creek feature excluded from the field list. ? is uncertain and stays out of the field list and training. Omit the letter when unknown. |
| Site `points` | East/north offsets from the waypoint and signed vertical offset `dz` relative to the stated reference surface. Point role is `ground`, `low`, or `other`. A low sample uses a negative offset. Optional classification and original pulse/source/acquisition IDs remain distinct. |

The plots use supplied samples and independently scaled axes. Only points within ±1 horizontal unit of each section axis appear in that section. The maximum offset is sample-relative, and neither it nor acquisition counts establish cave depth or independent flights. The viewer keeps coincident records while counting each low sample position once. A source rank or score is an imported claim. Label transformations and independent inference have yet to be verified against the original pipeline.

Reviews, field notes, priority, and field outcomes are separate from the imported evidence. A field outcome requires a note. Synthetic fixtures have no field outcomes or downloads. Only explicitly kept A/B/C candidates can enter GPX or GeoJSON. Reference pins, S, and ? stay out, while a single-return B may be kept. Reviewer priority ranks exported leads before original import order. Follow the current access rules for any real field work.

## Reproduce and measure after source arrives

Freeze the original source, config, labels and sample checksums. Run one strong and one doubtful case before tuning. Save independent predictions before applying known pins or reviewer-based pruning. Preserve delivered field lists separately. Hold out whole properties and a final untouched area, then compare surface-only and surface-plus-raw at the same review budget. Report missed stages, reviewed precision, reference recall, unresolved fraction, reviewed leads per area, reviewer time, compute, and cost. Treat A/B/C as evidence categories. Report physical outcomes only when supported by field records.

Direct LAS/LAZ processing, producer-specific conversion, evidence image attachments and new algorithm claims are pending source and sample verification. This first version uses bounded synchronous JSON validation and imports precomputed samples. It adds no heavy job or Ranch-wide processing.
