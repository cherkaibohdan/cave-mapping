# Karst map sources and checks — 2026-11-27

The map uses one Karst toggle. It shows USGS 2014 regional geology nationwide, with mapped Virginia sinkholes added automatically at zoom 11 and above inside the coverage bounding box. This improves the source vintage and available rendered detail over the previous 1984 national overview. It does **not** establish the accuracy of cave locations or predict entrances.

## National coverage

Scientific source: [USGS Open-File Report 2014–1156](https://pubs.usgs.gov/of/2014/1156/), *Karst in the United States: A Digital Map Compilation and Database*. The data describe karst and potential karst/pseudokarst geology. They combine sources with different map scales and are described by USGS as preliminary. A tile's zoom level is not a measurement of geological accuracy.

The public Esri-hosted copies retain the USGS report attribution. These are Esri-hosted services, not USGS-hosted services:

| Layer | Metadata and complete color legend | Verified image |
| --- | --- | --- |
| Carbonate | [Service](https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/Carbonate_Karst/MapServer), [legend](https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/Carbonate_Karst/MapServer/legend) | [z9/y198/x133](https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/Carbonate_Karst/MapServer/tile/9/198/133): HTTP 200, PNG 256×256, 13,041 bytes, 51,912 nontransparent pixels |
| Evaporite | [Service](https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/Evaporite_Karst/MapServer), [legend](https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/Evaporite_Karst/MapServer/legend) | [z8/y101/x57](https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/Evaporite_Karst/MapServer/tile/8/101/57): HTTP 200, PNG 256×256, 18,034 bytes, 21,968 nontransparent pixels |
| Sandstone | [Service](https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/Sandstone_Karst/MapServer), [legend](https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/Sandstone_Karst/MapServer/legend) | [z8/y90/x61](https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/Sandstone_Karst/MapServer/tile/8/90/61): HTTP 200, PNG 256×256, 3,132 bytes, 4,130 nontransparent pixels |

All three services advertise cached native levels 0–14. Terra overzooms existing images beyond 14 through the base map's maximum of 19; this adds no new geology detail. Colors distinguish rock type, climate, and burial conditions; the linked legends are authoritative. All three legends belong in the source dialog, since the carbonate legend alone does not explain evaporite/sandstone colors.

## Regional detail

[Virginia Energy KarstView](https://energy.virginia.gov/gis/rest/services/DGMR/KarstView/MapServer), [sinkhole polygons, layer 5](https://energy.virginia.gov/gis/rest/services/DGMR/KarstView/MapServer/5), [legend](https://energy.virginia.gov/gis/rest/services/DGMR/KarstView/MapServer/legend).

The publisher describes approximately 37.5 mapped 7.5-minute quadrangles along the northern Shenandoah Valley I-81/US 11 corridor. Metadata specifies geology compiled at a nominal **1:24,000** and sinkholes derived from **1-meter LiDAR**, followed by manual editing. Coverage is partial; absence of a polygon is not evidence that an area lacks sinkholes or caves. A mapped sinkhole is not a verified cave entrance. Terra displays original sinkhole polygons, not an inferred cave score.

Verified the actual [transparent export](https://energy.virginia.gov/gis/rest/services/DGMR/KarstView/MapServer/export?f=image&bbox=-78.6,38.7,-78.4,38.9&bboxSR=4326&imageSR=3857&size=512,512&format=png32&transparent=true&layers=show:5): HTTP 200, PNG 512×512, 12,161 bytes, 3,101 nontransparent pixels. Terra requests ordinary visible map tiles through ArcGIS export in EPSG:3857, bounded to the region, capped at native zoom 14, with no feature bulk download.

The [Kentucky 1:24,000 potential model](https://kgs.uky.edu/arcgis/rest/services/GeologicMapData/KY24KKarstPotential_WGS84/MapServer) was evaluated and excluded. The [publisher's current help](https://kgs.uky.edu/kgsmap/helpfiles/karst_help.shtm) says it needed improvement before sharing and is being updated. Its old indexed availability is not evidence that it is a usable published upgrade. Kentucky's published [1:500,000 layer 11](https://kgs.uky.edu/arcgis/rest/services/KY_Geo/MapServer/11) remains an optional future regional source; it is not active here.

## Integration and recovery

`TerraKarst.create(map, onError)` is synchronous. Load `tile_recovery.js`, then `karst_layers.js`, then `app.js`. The returned controller has `layer`, `setEnabled(bool)`, `retry()`, `description()`, and `sources`. It internally registers each concrete layer with the existing tile retry helper. Do not register the group itself with that helper. The callback receives failed source names, suitable for combining with base-map failures.

Keep one toggle. Refresh the short `description()` text on toggle and map moves. Source descriptions and full legends are in `TerraKarst.sources`. Additional image CSP origin required: **`https://energy.virginia.gov`**. National and fallback tiles use existing **`https://tiles.arcgis.com`**. No new `connect-src` permission is needed because map images load through image elements.

Transient tile errors retry twice. A failed state service leaves national geology visible. Failed national tiles reveal the previous USGS/NPS/AGI overview beneath them; its attribution is visible only while active. Recovery removes the overview. Manual retry restores state detail and redraws active tiles. Disabling karst removes overlays and clears their reported errors.

## Verification

- Four representative live image requests, all four returned real nontransparent PNGs as recorded above. This checks service/rendering availability, not geographic truth against surveyed caves.
- Four additional close-zoom positions, each requested with and without `blankTile=true`, returned HTTP 200 PNGs in all **8/8** requests. Empty geology tiles returned tiny valid images rather than errors. This avoids treating unmapped geology as a service failure.
- Metadata verified for all three national services, Virginia layer 5, and Kentucky published/withdrawn alternatives.
- `node --test apps/public_explore/test_karst.cjs`: **5/5 passing**. Tests exercise the real tile recovery helper with mocked map lifecycle: synchronous initialization/native zoom, automatic bounded state activation and export coordinates, state failure/retry, national fallback/recovery, and disabling without stale errors.
- Browser visual integration remains a root-agent check after wiring the module into the app.
