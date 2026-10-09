# Terra public app — 2026-10-09

A plain map workspace with persistent accounts and contributions. This app is separate from the existing private survey, scan and LiDAR-review tools. No private mapping APIs or stores are mounted.

## Local run

```sh
python -m venv .venv-public
# Windows:
.venv-public/Scripts/python -m pip install -r apps/public_explore/requirements.txt
.venv-public/Scripts/python apps/public_explore/server.py
# Linux: use .venv-public/bin/python instead.
```

Open http://127.0.0.1:8781/. Data is stored in the ignored `data/private/public-explore/` directory: SQLite records and an attachments directory. Set `TERRA_DATA` to an absolute private path for a different storage location. Do not serve that directory from a web server. The first implementation's browser-local saves/journal are no longer the active store; its JSON exports can be retained, but no automatic migration/import has been implemented.

## Built

- Map, search, type/access filters, saved places, My places and journal; no hero section or marketing panels.
- Account creation, sign-in/out, password changes, hashed passwords, expiring server sessions, HttpOnly/SameSite cookies, Origin and CSRF checks, and basic rate limits.
- Password recovery with expiring, hashed, single-use tokens and session revocation. Email delivery requires SMTP configuration. No email sent during development. Recovery token, expiry and mail-failure behavior tested with a fake mailer; real deliverability remains unverified.
- Server-backed places, dated/private or shared notes, file attachments, per-account saves and JSON export.
- Uploads capped at 20 MB/file and 100 MB/account. Allowed documents, images, GPX/KML/GeoJSON and text files are downloaded as attachments, never executed or rendered inline. Access checks apply to every file request. Public file sharing is opt-in. No malware scanning is provided; files remain untrusted downloads.
- Multiple named entrances with independent access labels; passage lines and footprints stored as validated GeoJSON. Draw entrances and lines on the map, pick the place point, or import a FeatureCollection. Export place geometry. Supports Point, LineString, MultiLineString and Polygon; no underground route solver or validated exit/access claims.
- Public source and permit/booking links. Permit URLs can be added now; no SCCI permit integration or imported SCCI records yet.
- Private-by-default locations; a public submission requires a source and publication permission, then reviewer approval. Sensitive records cannot be submitted. Editing a public place hides it until reviewed again. Optimistic versions protect edits and review from stale overwrites.
- Reviewer controls to approve/return places and remove shared notes/files. Account promotion is a local operator command; signing up never grants reviewer powers. Place authors and reviewers can view private/pending place records; personal unshared notes/files stay scoped to their author in the app.
- Separate container deployment configuration, HTTPS reverse proxy, persistent volume, health check, backup command and focused GitHub Actions workflow.

## Map layers and source limits

- Street: [OpenStreetMap](https://www.openstreetmap.org/copyright). Keep attribution; do not bulk-download tiles. Review provider limits before significant traffic.
- LiDAR / elevation: [USGS 3DEP ImageServer](https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer), multidirectional bare-earth hillshade. Resolution varies by location and zoom; this is not uniformly 1 m LiDAR, cave detection or underground geometry. No raw LiDAR processing is performed here; the existing advanced tools remain available separately.
- Karst: [US karst tile service](https://tiles.arcgis.com/tiles/hoKRg7d6zCP8hwp2/arcgis/rest/services/uskarst/MapServer), USGS OFR 2004-1352 with NPS/AGI classifications, compiled by Esri. Based on the 1984 national map at 1:7,500,000, for broad regional use only. Attribution retained; no tile export or scraping. High zooms enlarge the regional layer rather than increasing geological accuracy.
- Imagery: [USGS imagery service](https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer).

All three external geology/elevation/imagery services returned real image responses for a representative Mammoth Cave-area request on 2026-10-09 (HTTP 200; 3DEP 10,551 bytes, karst 8,293 bytes, imagery 12,025 bytes). That validates those requests, not nationwide coverage or continuous availability. Browser layer switching and the karst overlay were also inspected. External map services receive IP/map-area requests, even for private records. No browser geolocation or analytics.

Six managed visitor sites seed the public catalogue. The original editorial summaries cite NPS or Virginia DCR pages checked on 2026-10-08. Their regional markers are manual estimates to 0.1 degree, not entrance positions. Their absence of mapped passages is intentional; no invented public underground routes were added.

## Review and permitted data

Register a reviewer account, then run on the authorized server:

```sh
python apps/public_explore/server.py --make-admin reviewer@example.com
```

Review pending records in the app, inspect the actual source/publication permission and sensitivity, then confirm publication. No automated account may self-approve a new place. This app does not scrape the internet. Broad ingestion is later work: use licensed/publicly permitted source material, retain provenance and access restrictions, and queue records for review. A visible coordinate is not automatically appropriate for public cave publication. Ian's scans, cave names and exact locations must never enter the public catalogue.

## HTTPS deployment

From `apps/public_explore/` on a VPS with Docker/Compose and ports 80/443 available:

1. Copy `.env.example` to `.env`; set a real `TERRA_DOMAIN` with DNS pointed to that server.
2. Configure SMTP host, port, username, password and sender if enabling recovery. SMTP uses STARTTLS with server certificate and hostname verification. Keep `.env` out of Git; it is ignored.
3. Run `docker compose up -d --build`. Caddy terminates HTTPS; the app has no directly published port. `TERRA_ORIGIN` must match the browser's public origin exactly for cookie/CSRF checks.
4. Register and locally promote the intended reviewer. Confirm HTTPS, registration/login, recovery delivery, upload/download permissions, map tiles and moderation in the deployed browser.

The Docker build copies only this app and its curated seed data. It never includes the private mapping app, repository root or private data. The app container runs as an unprivileged user. Production containers/HTTPS were not run here: Docker and authorized VPS access are unavailable. This configuration is reviewable deployment work, not a claim of live production readiness. For an existing proxy, run the app privately behind it with `TERRA_ORIGIN=https://your-domain`; external binding without an HTTPS origin is refused.

Rate limits are process-local. The supplied proxy uses a dedicated network and fixed IP; Uvicorn trusts forwarded client addresses only from that proxy IP. If using another proxy, set `TERRA_PROXY_IPS` to its exact trusted IPs, keep the app port private, and verify client-address handling. If the chosen Docker subnet conflicts with the VPS, change the network and both fixed IPs together. Without trusted forwarding, limits apply to the immediate client (and can be shared behind a proxy). Use one app instance for this SQLite launch and add proxy abuse controls before broad traffic. Session cookies have a seven-day expiry. No email ownership verification, cross-account collaboration invitations, reports queue, offline maps, photos displayed inline, or bulk importer yet. No load test or independent security audit has been completed.

## Backups

For a live-consistent complete backup, stop the app, snapshot the database and attachments volume together, then restart it. In the supplied Compose deployment the named `records` volume holds both. Encrypt and restrict backup access because records can be private. Test restoration before launch.

The local operator command below uses SQLite's online backup API for a database snapshot; back up attachments separately, with writes stopped, for a full restore:

```sh
python apps/public_explore/server.py --backup /private/path/terra.sqlite3
```

Account JSON export contains owned places, notes, save IDs and file metadata. File bytes require a full server backup or individual downloads. It is an export, not an automatic full restore.

## Verification — 2026-10-09

```sh
pip install -r apps/public_explore/requirements.txt -r apps/public_explore/requirements-test.txt
python -m pytest apps/public_explore/test_server.py -q
node --check apps/public_explore/static/app.js
```

24/26 focused tests passed: accounts, password hashing and rotation, cookie flags, CSRF/Origin checks, login throttling, session expiry, private record/file isolation, reviewer publication, edit-version conflicts, sensitive/unsourced rejection, public-vs-private notes/files, date/URL/geometry validation, file limits and path handling, Unicode filenames, save/export, persistence across app recreation, cascading attachment removal, shared-content moderation, password recovery single-use/expiry/revocation/failure, SMTP certificate verification before credentials, database-and-attachment restore, and static isolation.

Browser verification: account creation, private storm-drain record, two separately placed entrances and a drawn passage, permit link display, literal-text note storage, file upload, layer selection and overlay display. These UI fixtures are synthetic and private; they establish functionality, not real passage accuracy or safe traversal. Desktop/mobile map layouts and persistence through an actual local server restart were inspected. The disposable private UI fixture was deleted afterward. A database backup of seven pre-cleanup records passed SQLite integrity checking; a separate local test restored an account, place geometry, note and attachment from a database-and-files backup. Deployed-volume restoration remains untested. Old local MVP styling was removed. Existing scientific tools were not edited or retested.

VPS host, SSH user/authorized connection, intended domain and SMTP settings remain necessary to deploy and validate the actual public service. Next product test: unfamiliar users create and revisit legitimate records across two devices, followed by a source-grounded, permitted regional catalogue expansion.
