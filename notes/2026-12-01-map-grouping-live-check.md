# Map grouping: live check on the real export (2026-12-01)

Run: `apps/public_explore/test_map_grouping_live.cjs` against the assembled export in `../terra-compact-map-check`
(hosted build, public data only), headless Chrome, Playwright, phone 390x844 touch and desktop 1366x860, zooms 14/16/18.

## Counts (measured)
- Export: 267,002 records = 262,221 catalog records + 4,781 survey areas. Every record sits in exactly one dot.
- 11,321 same-site groups; 9,542 visual clusters holding 41,386 records; widest cluster 1,200 m.
- 142,031 catalog records have only a generic label (no specific name). 4,070 names stay several separate sites
  (most repeated: "mineshaft" 3,975, "abandoned railway tunnel" 1,648, "disused railway tunnel" 830).
- Pluto's Cave (`osm:node/410405044`): one dot with 7 records = a 6-record site (4 OSM nodes, USMIN 58997, its survey area)
  plus Hotlum Sky Light (`osm:node/468145776`), which stays a separate, differently named record.
  Popup: title "Pluto's Cave", "6 records at this site", the sky light under "Nearby, recorded separately".
  Checked at z14/16/18 on phone and desktop, and on the cold deep link `/#/catalog/osm%3Anode%2F410405044`.
- Dots are 10.0 px at every zoom and scenario; hit targets 32 px (phone) and 22 px (desktop).

## What failed first, and why
1. "Attempted to load an infinite number of tiles": test bug. Without `--zooms` the zoom list was parsed from the export path (NaN).
2. Phone-only page error (`layerPointToContainerPoint` of null): real bug in `site_groups.js`. Re-anchoring the popup to the dot
   triggered a second autopan; stopping the first pan fired `moveend`, which redrew the layer and closed the popup mid-call.
   Fixed: the click is snapped to the dot before the popup opens, and the popup-open re-anchor no longer pans.
   The export's `site_groups.js` and its `?v=` reference in `index.html` were synced (now `4a8b3abd0287`).
3. Test-only: Playwright could not serialize the returned map object; 0x0 clipped paths were counted as dots;
   the hosted build's `/api/workspace` probe 404'd on the static test server (now answered 401, signed out).

## Touch targets after the repair
Each dot's tap target shrinks toward the midpoint to its nearest neighbor. The final browser sweep found the correct target at all 105 visible phone centers and all 175 desktop centers. All 24 direct presses opened the expected records across both layouts. The closest tested pair was 5.4 pixels apart. The drawn dots stayed 10 pixels across at zooms 14, 16 and 18.

## Not covered
No real finger or device testing; Chrome only; tiles were blocked (offline), so basemap rendering was not exercised.
