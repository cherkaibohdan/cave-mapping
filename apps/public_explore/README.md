# Terra public exploration MVP — 2026-10-08

A public discovery companion to the existing private Terra tools. No build step or new service dependencies. The existing `apps/lead_review`, survey, scan, LiDAR and private-data workflows are unchanged.

## Run locally

From the repository root:

```sh
python apps/public_explore/server.py
```

Open http://127.0.0.1:8780/. The review session used port 8781. This server only serves `static/`; it has no private Terra API, repository directory mount, or accounts.

## Implemented

- Responsive Leaflet/OpenStreetMap browse map, accessible place cards, search by place/state, type and access filters, map refit and empty states.
- Linkable hash-route details (`/#/place/staple-bend`) with access restrictions, hazards, land manager, source URL, review date and approximate-location disclosure.
- Saved places and dated exploration journal in browser storage; delete individual entries and export both as JSON. Storage failures show a warning; no cloud sync or automatic backup.
- Six managed visitor sites: Mammoth Cave, Carlsbad Caverns, Jewel Cave, Wind Cave, Staple Bend Tunnel and Natural Tunnel State Park. Cave/tunnel/heritage types and guided/trail/viewpoint access are represented.
- Source/privacy explanation, safe text rendering, keyboard focus styles, native dialog focus trapping, and tile-failure notice with working list fallback.

## Data policy

The catalogue is authored in `static/model.js`. Each original summary cites its official NPS or Virginia DCR visitor page. Source review: 2026-10-08. Dates are editorial checks, not live closure verification. Regional markers are manual estimates rounded to 0.1 degree, not measured visitor-centre positions, entrances, routing endpoints or precise cave coordinates. Natural Tunnel is explicitly a viewpoint listing, not railway access permission.

No Urbexology code, location database, copy, photographs or design assets were used. Its public map/search/filter/saved-place structure informed the feature selection. No private Terra records or Ian's cave data were read into this app. New listings require editorial review of legitimate public visitor promotion, publication permission, access restrictions and sensitivity. Do not expose sensitive wild caves even if coordinates can be found elsewhere. Do not import private surveys.

Leaflet 1.9.4 is copied from Terra's existing vendor directory, with its upstream BSD license included. OpenStreetMap attribution remains visible. Tiles are external and require a connection; visitors' IP and requested map area reach the tile provider. No location tracking or analytics. Review OSM tile usage policy and use an appropriate provider before substantial traffic; do not add bulk/offline tile downloading.

## Verification

```sh
node --test apps/public_explore/model.test.cjs
python -m unittest discover -s apps/public_explore -p test_server.py -v
node --check apps/public_explore/static/app.js
```

2026-10-08 results: 7/7 Node tests and 2/2 HTTP test methods passed. HTTP checks covered five public assets/security headers and seven blocked private-path/API/directory requests. Browser checks covered tunnel filtering (six -> one), save, detail route, add journal entry, literal HTML text rendering, reload persistence and downloaded JSON (one save, one log). Desktop and 390 x 844 mobile layouts visually reviewed. Export download-event tracking timed out in the automation tool, but the downloaded file was independently inspected and contained the expected data. Deletion uses an inline two-click confirmation; browser verification removed the disposable test entry successfully. Whole private mapping suite was not rerun: no existing mapping files changed and its scientific dependencies are not installed here.

## Hosting boundary

Deploy ONLY `apps/public_explore/static/` as a static document root behind HTTPS, or run this server behind an HTTPS reverse proxy. Preserve the CSP/security headers in `server.py` if using a static web server. Hash-route deep links need no server rewrite. Do not deploy the repository root, private server, data directories, or `.git`. Keep the current marketing site and private tools until the new route/domain is agreed. No deployment has occurred; VPS host, username, authorized SSH connection/key path and public domain are needed.

## October / November launch limits

This is a small-catalogue, device-local MVP, not a multi-user platform. No accounts, sync, log import, public submissions/moderation, photos, live closures, payments, offline basemap or advanced-tool integration. Location data is intentionally coarse. Detail pages are shareable in-app routes, not independently rendered SEO pages. No retention or willingness-to-pay evidence exists. Local-storage failure and unavailable-basemap UI paths are implemented but still require fault-injection browser QA; 

Next: publish a private/staging HTTPS preview when VPS access is supplied, verify target-browser storage failures, then test whether unfamiliar users can discover a relevant permitted place, save it and record a visit without assistance. Expand the permitted regional catalogue based on those tests before adding accounts or paid features.

