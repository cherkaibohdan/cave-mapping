# U.S. cave survey areas, November 28, 2026

Terra release `usareas20261128a` added 1,414 public areas to the existing 3,052. The [reviewed batch](../notes/ian/public-source-pilot/reviewed-us-survey-areas-20261128.json) includes the source links, access label and radius method for every area.

| Survey | Input | Public map representation |
| --- | --- | --- |
| Pennsylvania Geological Survey | 191 records classified as caves, drawn from historical geological publications | 128 occupied 0.025-degree cells. Each circle covers its cell and links to the contributing record IDs. The state reports variable positional accuracy. |
| Indiana Geological Survey | 1,314 polygons with entrance density from 0 to 14 per square kilometre | 1,286 positive-density polygons. The published value retains its units. A circle covers the polygon vertices and its center represents the area. |

Both inventories omit site-specific visiting rights. Every access label is **Unknown**. Indiana rows also link to the DNR registration process for eligible caves on state forest land. The county in the title describes the circle center where it falls inside a Census county boundary.

## Original data

- Pennsylvania Department of Conservation and Natural Resources, Bureau of Topographic and Geologic Survey. Terra filtered the cave class, grouped records by grid cell and added enclosing circles. The original inventory uses several survey methods and does not identify which sites were field checked. [Inventory and terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=DCNR_PAKarst.xml) · [State layer](https://www.gis.dcnr.state.pa.us/agsprod/rest/services/topo/Pubs_Pilot/MapServer/13)
- KARST_CAVE_DENSITY_IN: Number of Mapped Cave Entrances per Square Kilometer in Southern Indiana (Indiana Geological Survey, Polygon Shapefile). The original layer represents regional distribution. Terra excludes zero-density polygons and adds a circle rounded up to the next 50 metres. [Survey](https://portal.igs.indiana.edu/arcgis/rest/services/Karst_Cave_Density/FeatureServer/0) · [Use terms](https://portal.igs.indiana.edu/arcgis/rest/services/Karst_Cave_Density/FeatureServer/info/iteminfo) · [State forest access](https://www.in.gov/dnr/forestry/properties/recreational-caving-in-state-forests/)
- U.S. Census Bureau TIGERweb county boundaries. [County layer](https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/State_County/MapServer/1)

## Reproduction and checks

The [converter](../scripts/terra_us_survey_areas.py) takes four paths in order: Indiana features, Pennsylvania features, counties and output. Use ArcGIS JSON with geometry and outSR 4326. Request the Indiana OBJECTID, GlobalID and CAVEDENS fields, Pennsylvania OBJECTID and KARST_TYPE with the cave class filter, and the Census STATE, NAME and GEOID fields for states 18 and 42. Preserve complete responses and check their lengths against the source count queries. The approved batch can be restored independently of the source servers.

All 191 Pennsylvania records and all 1,286 positive Indiana polygons were accounted for. An independent check tested 6,773 input points and polygon vertices for containment. Eight sampled source links returned the expected contributing records. Staging and public API checks matched all 1,414 names, geometries, access notes, methods and source links. A second import added zero. The wide-view map distributes its existing 750-marker allowance across visible regions.

## Historical and community leads

Washington DNR's 1963 survey links cave names and aliases to descriptions and maps. Wyoming's 1976 bulletin describes 271 caves according to its preface and deliberately locates them at map-sheet resolution. Historic sheet names need an edition and scale before they support a circle. A KTAG map discussion provides regional survey leads and explains how quadrangle counts were aggregated. These three sources contributed research leads to this pass. [Washington IC 40](https://dnr.wa.gov/sites/default/files/2025-04/ger_ic40_caves_of_wa.pdf) · [Wyoming Bulletin 59](https://www.wsgs.wyo.gov/products/wsgs-1976-b-59.pdf) · [KTAG discussion](https://www.reddit.com/r/caving/comments/l54gsd/caves_of_kentucky_tennessee_alabama_and_georgia/)
