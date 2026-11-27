# Terra simple map release — 2026-11-27

The live class beta now uses one map for user places, sourced search circles and the open-data catalogue. Discover is removed from navigation; the former Search areas address redirects to the Map. The experimental raw-return interface is disabled. Existing advanced mapping code, prior evidence and account exports are retained.

## Delivered

- Source circles appear on the main map and share name/type filters. Each detail keeps the original links and the radius method behind a disclosure. Signed-in users can attach a location, private note and files, then separately request publication review.
- The refreshed catalogue contains **540,016 visible entries**, including **84,258 cave entries**, after grouping 14,993 duplicates. Four datasets supplied 555,009 distinct source records. Original links, licences and access labels are preserved. These are source positions, not confirmed entrances. Unknown coordinate precision is not turned into an invented circle.
- Karst uses the **USGS 2014** regional geology layers. Published Virginia sinkhole polygons appear automatically at useful zooms, with partial coverage and nominal **1:24,000** geology explicitly described. More zoom levels do not establish greater source accuracy. Provider failures retain available layers and offer retry.
- Terrain imagery remains in the base-map selector. The separate discovery workflow and catalogue scan shortcut are removed from the normal beta.
- A spatial query-plan repair allows the full imported catalogue to finish duplicate matching/indexing. Account data stays separate from replaceable catalogue data.

## Verification

- **350 Python tests and 16 subtests passed**; **26 JavaScript lifecycle/map tests passed**. The new Node suites are included in CI.
- **16 real-data HTTP checks passed on staging and again on the live service**, covering catalogue totals, clusters, cave filtering, Mammoth/Postojna/Blue Ridge searches, source details, source circles, legacy redirect and disabled raw interface.
- In the real browser, the simplified map and source radius rendered; a private observation was saved, recovered after reload and hidden on logout. On the live service, an imported Postojna Cave entry was saved and remained in Saved after reload. Existing private class notes and the attachment were retained.
- In the checked live Virginia view, **36/36 requested map images loaded** across OSM, USGS/Esri and Virginia Energy, with no failed images or browser error logs. This is one observed map view, not a claim of universal provider uptime.
- Fresh extraction of the updated class ZIP recovered sign-in, private observations, notes, file bytes and historical raw records. Guest access to the private attachment remained blocked. The local backup contains **2,304 real source records** as a clearly labelled sample, plus fictional class account records; the live catalogue contains the full dataset.
- The revised Word report was rendered and all five pages visually inspected. Its finance section and workbook were preserved; unknown actual costs and deferred feedback remain explicit.

The source-map reviewer found and repaired session-cache, stale navigation, source-layer and fit-bounds issues. Review is saved in [the review record](terra_simple_map_review_20261127.md). Claude Code's existing login was expired; no Claude review is claimed. Independent Codex review and actual tests were used.

## Deployment and rollback

Live URL: <https://runner-instrument-mean-reported.trycloudflare.com/>.

The reversible branch is `codex/simple-map-20261127`. VPS release `simple20261127b` replaced `class20261127d`, after staged verification. The prior release remains available. A full account/file/data backup was taken before switching; no private cave/ranch data was added to public commits or demos. The full catalogue snapshot and import cache remain outside Git.

All collection jobs completed; no perpetual scraper remains running. No paid service or new commitment was added. Temporary hosting, disabled reset email and absent account-wide deletion remain beta limitations. The source-circle list currently fits the small reviewed set; future large document-derived imports need server-side viewport pagination.

See [catalogue refresh evidence](terra_catalog_refresh_20261127.md), [karst source evidence](terra_karst_layers.md) and [class report](terra_class_final_20261127.md).
