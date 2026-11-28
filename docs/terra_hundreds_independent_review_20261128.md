# Independent review of the large source-circle release — 28 November 2026

Reviewer: separate Codex agent that did not author the runtime or Lazio adapter
changes. This is an actual source/code/test review, not a Claude review.

**Conclusion:** no release-blocking issue found in the reviewed runtime changes
or the 2,149-record Lazio payload. Publication remains conditional on the release
owner's full regression and staged import succeeding. This review did not publish
data or operate a production account database.

## Runtime and privacy review

Reviewed the current changes to `import_source_circles.py`, `observations.py` and
`static/source_areas.js`, together with their regression tests.

- The operator's reviewed public import limit increases to 5,000. Public imports
  still require the explicit reviewed flag, a different existing administrator
  reviewer, a valid source per record, the minimum public radius and a false
  sensitive flag. Deleted authors are rejected. Existing records are skipped,
  not overwritten. The private-import quota remains 300; the interactive
  creation endpoint was not changed.
- The compact listing uses the same visibility predicate as the full listing:
  guests see public rows, owners additionally see their own rows, administrators
  additionally see pending rows. It omits source documents and extraction text;
  the existing detail visibility/redaction logic remains in place. `owner` is a
  boolean relationship to the current account, not the source account's ID.
- Pagination is bounded, requests one extra row to detect another page and has
  a deterministic ID tiebreaker. The UI fetches up to 15,000 compact rows, with
  the existing cancellation/account-change guards still present. Opening an area
  fetches the full detail separately, so removing source fields from the listing
  does not remove citations from the detail.
- No new UI page, account authority, public file exposure or publication route
  was introduced by this expansion.

### Browser finding and repair reviewed

The release owner's real-browser check found an existing **Fit map** failure:
the bounds helper created an unattached Leaflet circle and called `getBounds`,
which requires the circle to have a map. The earlier test double allowed that
invalid call and concealed the defect. This was a real observed failure, not a
newly inferred risk.

Reviewed the repair: Fit map now extends geographic bounds directly using a
conservative radius envelope and no unattached map object. The selected-circle
detail path still calls `getBounds` only after its layer group is added to the
map. The updated test double throws on unattached-circle bounds; this reviewer
reran the complete source-area UI selection after the repair: **14/14 passed**.
The release owner remains responsible for confirming the real-browser repair.

## Lazio adapter and real-data review

Independently read `scripts/terra_registry_circles.py`, the complete native WFS
export and all 2,149 app-ready documents. Recomputed cell centres and source-ID
joins separately from the adapter, rather than accepting its audit counts.

- 2,149/2,149 documents pass the actual app schema and join to distinct source
  catalogue IDs. Source-record URLs address the matching WFS feature ID.
- 2,149/2,149 native geometries have 250 m square-cell bounds. Independent
  conversion differs from saved circle centres by at most 0.0069 m. All
  10,745 supplied source vertices are inside the 250 m planning circles;
  the largest measured corner distance is 176.836 m.
- All access values remain Unknown. The method explicitly says cell centres
  are not entrance coordinates and that error beyond the source cell is unknown.
  Attribution and the modification notice remain in the payloads. Shared cells
  retain distinct source records rather than becoming fictitious entrances.
- Three additional live official WFS records, different from the adapter author's
  first/middle/last checks, returned HTTP 200 and exactly matched their saved bulk
  records: feature IDs `.7`, `.1567` and `.2079`.
- The [regional dataset](https://dati.lazio.it/it/dataset/catasto-delle-cavita-naturali-del-lazio)
  explicitly describes 250 m aggregation. Its UI says no licence found, but
  the actual CKAN distribution records `cc-by4`, and the matching
  [Italian national catalogue](https://www.dati.gov.it/node/view-dataset/dataset?id=e51bd6c2-97d7-411b-a3b1-c9590d187145)
  explicitly lists the spatial distribution as CC BY 4.0. This discrepancy was
  checked against the primary records rather than treating the blank UI as proof
  of either permission or prohibition.

Reviewed payload SHA-256:
`29751fd67653180200243c6caba1864110905623c9328f97ba701cea41254a7a`.

## Independently run checks and limitations

- Source-area UI regression: **14/14 passed**, including a fresh run after the
  Fit map repair described above.
- Lazio adapter safeguards: **38/38 passed**.
- Inventory safeguards from the separate geological-source work: **12/12 passed**;
  all 829 documents in that batch also pass the app schema.
- The three new runtime checks for compact-page privacy, reviewed bulk imports
  and deleted-author/oversized-batch rejection independently passed **3/3** in
  2.96 seconds. Initial restricted test runs stalled before reaching the app:
  a minimal health-request probe located the stall in Windows asyncio's internal
  loopback socket pair. Re-running with local loopback enabled resolved it.
  Actual logs and before/after source hashes are in the private review receipt.
- The release owner separately reports 464 passing Python regressions. That is
  the release owner's run, not an additional independent run by this reviewer.

The existing map renders a bounded subset of visible areas at once and asks users
to narrow by zoom/search. The 15,000-row client ceiling and offset pagination
during concurrent changes remain scaling limits beyond this roughly 3,000-record
release. This review does not establish physical cave accuracy, current access,
rigging or entrance safety, and does not claim user feedback was collected.

Actual private evidence is saved next to the repository in
`terra-hundreds-20261128`: `independent-review-lazio.json`, the fresh WFS response,
`independent-review-ui.txt`, `independent-review-registry.txt`, and the runtime
check receipt when complete. These are machine checks, not field observations.
