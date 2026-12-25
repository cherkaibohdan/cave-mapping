# Terra lead finder · 2026-12-25

Open **Lead finder**, tap an area, then pan or zoom to frame the search. Select **Scan area**. Choose a thumbnail to center the map, filter saved picks or copy the GPS coordinates. The shortlist lasts until a successful replacement scan or a reload. Sample mode uses 14 pairs of [existing anonymized images](../portfolio/assets/hero/) without coordinates. Samples never replace empty or failed searches.

## How it works

The browser requests a single-band grid from [USGS 3DEP](https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer) using the [image export interface](https://developers.arcgis.com/rest/services-reference/enterprise/export-image/) and the [existing projection](../src/cavemap/leads/dem.py). The service sees the requested extent. Grid spacing is about one metre. Coverage and source resolution vary.

The [detector](../class-map/terrain.js) floods the surface inward from open boundaries. It groups closed hollows, filters flat pond-like floors and long channels, then ranks candidates by depth, steepness and compactness. It keeps up to 24 candidates spaced at least eight metres apart. Hillside openings can be missed and excavations can look similar to entrances. No result confirms a cave. The browser estimates surface shape only. It does not analyze raw laser returns or score geological layers.

## Preview

The [standalone build](../class-map/README.md) contains the public catalog. Map tiles and USGS scans need internet access. The upload icon opens a local Esri ASCII grid with metre units and 16–1024 cells per side. Local grids have no verified coordinate system, so they show terrain without map markers. Scans do not write to the shared database. Accounts and private pins stay on the hosted site.

Run `node --test tests/terra-field.test.cjs apps/public_explore/static_demo/hosted/worker.test.mjs`. Verify a real scan, phone layout and account controls on a hosted preview before release.
