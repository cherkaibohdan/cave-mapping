# GSI / BRGM inventory peer review — 2026-11-28

**No launch blocker found in the reviewed 829-record batch.** This is an independent review by the Lazio adapter agent of `scripts/terra_karst_inventory_circles.py`, its tests, cached primary sources and actual output. It is not a Claude review or field verification.

## Checks actually run

- Rebuilt the batch entirely from its hashed caches: **829/829 payloads exactly match** `inventory-circles.json`; exclusion counts match the saved manifest.
- Ran the adapter's 12 tests together with the Lazio adapter's 38 tests: **50/50 passed**.
- Independently traced **588 GSI circles** back to the raw attributes. Every source identifies the feature as `Cave`, supplies an explicit positive `XYACCURACY` bound, and the generated evidence URL uses that record's object ID. Unknown accuracy is not converted into a guessed radius.
- Independently traced **241 BRGM circles** back to the department CSVs. All are explicitly public, classified `naturelle`, and have declared positioning and positive `precisionXY` of at least 250 m. Commune centroids and the French cellar category `cave` are excluded. Every evidence URL ends with the matching original cavity identifier.
- Recomputed all **829 coordinates with pyproj** using EPSG:2157 for GSI and EPSG:27572 for BRGM. Maximum difference from the adapter: **0.0068 m for GSI**, **0.0081 m for BRGM**. This confirms agreement between projection implementations, not source accuracy.
- For **829/829 circles**, radius equals the declared source precision rounded up to 50 m, subject to an explicitly described 250 m public planning floor. The floor is not presented as measured location error or a confidence interval.
- **829 unique source IDs**, no duplicated record identities; distinct records sharing a center are retained. All **829 access states are Unknown**, matching the selected raw records. Abandonment is not interpreted as public access.

Primary provenance reviewed: [GSI public cave inventory layer](https://gsi.geodata.gov.ie/server/rest/services/Groundwater/IE_GSI_Karst_Datasets_40K_IE32_ITM/MapServer/0), its [CC BY 4.0 dataset metadata](https://www.arcgis.com/sharing/rest/content/items/b945bec49b9f4a30b3288a341e312c8c?f=pjson), and [Géorisques reuse terms](https://www.georisques.gouv.fr/cgu). The batch retains original record links, source dates, structured precision, and attribution. The original agent also saved four successful BRGM report-page checks; their HTML precision fields match the corresponding circle radii.

## Limits and residual risks

This is a bounded regional inventory import, not an exhaustive internet crawl. Source positions and cave identities have not been checked on the ground. Inventory entries do not establish permission, current closure state, condition, equipment requirements, or a safe route. The delivered summaries and Unknown access labels preserve those distinctions.

For future source changes, conflicting repeated source IDs should be reported for review rather than silently retaining the first. The current real batch has no such conflict; its 829 original source IDs are unique. No present-batch blocker results from this hardening opportunity.

Actual independent results are saved outside Git in `work/terra-hundreds-20261128/inventory-peer-validation.json`; checker: `registry/verify_inventory_peer.py`. Reviewed batch SHA-256: `8eca8d097f58e9acaa001067a92e549993a29bf63148373e23dc26e280605308`.

No production database, public records, accounts or external service state were changed during this review.
