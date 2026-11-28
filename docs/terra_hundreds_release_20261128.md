# Source-circle expansion — November 28, 2026

The live Map contains **3,040 source-record circles**, previously 33. The additional
3,007 records were validated together and published in one transaction without
overwriting existing places. The existing 540,016-entry point catalogue remains
separate. No new map control, navigation page or discovery scanner was added.

| Added source | Records | Basis | Access |
|---|---:|---|---|
| [Geological Survey Ireland](terra_inventory_circles_20261128.md) | 588 | Explicit reported accuracy; clearly stated 250 m public planning floor | Unknown |
| [BRGM / Géorisques, France](terra_inventory_circles_20261128.md) | 241 | Public natural-cavity records with bounded precision; commune centroids excluded | Unknown |
| [Regione Lazio, Italy](terra_registry_sources_20261128.md) | 2,149 | Published 250 m square cells, converted to circles; source data dated 2021 | Unknown |
| [US NPS / Forest Service visitor sources](terra_us_circle_sources_20261128.md) | 29 | Six surface approaches and 23 explicitly chosen visitor planning buffers | 6 Closed, 13 Trail, 5 Viewpoint, 3 Tour, 1 Permit, 1 Unknown |

All 3,007 primary record identifiers are unique. The batch retains **10,553 source
entries**, including dataset/licence references. Source links, methods, historical
dates, attribution and known restrictions open in the existing detail sidebar.
Unknown accuracy/access was not converted into certainty or permission. In the
new batch, **2,979 access states remain Unknown**.

Different source IDs can describe aliases, surveys or separate entrances at the
same place. Independent review found 11 same-base-name/co-located pairs; these
remain attributed source records, not claims of distinct confirmed physical caves.
Lazio's 2,149 records occupy 1,637 cells; the existing shared-position marker groups
overlapping records and links to their individual sources.

## Verified behavior

- **464 Python tests plus 16 subtests and 36 JavaScript tests passed locally.**
  The main regression covered 448 tests; the 16 US-adapter tests passed separately.
- Independent agents reviewed runtime privacy/import boundaries and the sources.
  [Runtime/Lazio review](terra_hundreds_independent_review_20261128.md),
  [GSI/BRGM peer review](terra_inventory_peer_review_20261128.md), and
  [combined final review](terra_hundreds_final_review_20261128.md) record actual checks.
  Claude authentication remains expired; these are Codex reviews, not Claude reviews.
- All 829 GSI/BRGM projections independently agree with PROJ within 0.009 m.
  All 10,745 Lazio source-cell vertices fit inside their circles. This establishes
  source consistency, not independent field accuracy.
- Staging and public HTTP checks matched **3,007/3,007** imported records against
  their reviewed coordinates, radius, access, method and original source URLs/IDs.
  Both full and compact pagination expose all 3,040 public records without duplicates.
- The staged customer workflow passed private creation/editing, stale-write
  rejection, attachment privacy, recovery/session revocation, replay rejection and
  deletion of disposable accounts. Production accounts were not used for deletion.
- Compact map listing is **1,424,710 bytes**, versus **6,042,709 bytes** for full
  documents under identical JSON serialization: 76.4% smaller. Full documents are
  still fetched when opening a circle. The old 2,000-row loading ceiling is removed.
- Real browser testing found and repaired an existing Fit map error caused by
  asking an unattached Leaflet circle for map bounds. The stricter regression mock
  now reproduces that failure. Actual browser rechecks fitted Clare's 231 results
  and Lazio's 2,149 results, opened a sourced cell and verified Boulder Cave's closure.

The client loads up to 15,000 compact records and draws at most 750 visible circle
records at a time; zoom/search narrows the map. These remain explicit scale limits,
not claims of unlimited catalogue rendering. No extra service was introduced.

## Release and class copy

Live: <https://runner-instrument-mean-reported.trycloudflare.com/>.
Reversible release: `hundreds20261128b`; previous release: `circles20261127a`.
All 73 runtime file hashes matched the final package before switching. The switch
took a complete live backup at `/home/tradingbot/terra/backups/class-20261128T064832Z`.
The staging account database was never copied over production.

The fictional class backup restores 3,040 circles, its labelled 2,304-entry catalogue
sample, three accounts, private notes/observations and original attachments. Its
fresh-extraction check verifies source pagination and blocks guest attachment access.
The five-page company report and opening guide were updated; finance inputs remain
unchanged. To demonstrate the new coverage, search **Lazio**, **Clare** or **BRGM**
on Map, click **Fit map**, then open a circle's **Sources and location estimate**.

The [reviewed public batch](../notes/ian/public-source-pilot/reviewed-inventory-circles-20261128.json)
has SHA-256 `c0d77d2b1584d552a92c05301d2159401dd1134e47ae8c2ca878cc10b4b87ddc`.
Raw source caches, non-public administrative fields, live account state and private
test receipts remain outside Git. No merge, new paid commitment or external mail
occurred. The temporary hostname, absent SMTP, source age/accuracy, partial detailed
karst coverage and unmeasured customer outcomes remain existing beta limitations.
