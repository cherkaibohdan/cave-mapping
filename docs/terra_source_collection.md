# Terra source collection

The collector turns public documents into a private queue of clues. It keeps the original source link, cache checksum, source type, and short excerpts with locators. A person reviews what the source supports and creates the estimated circle through Terra's search-area form. Use the original link for public attribution and keep the local cache private.

## Start from search results

Gather links from public searches, maps, PDF inventories and discussions. Put each URL on the candidate list and add its provenance category. Reuse the list and private state folder on later runs. Include older URLs if you want to keep their records in the exported manifest.

```json
[
  {"url": "https://example.org/cave-tour.html", "kind": "organization"},
  {"url": "https://forum.example.net/threads/tunnel-visit.25/", "kind": "forum"}
]
```

```text
python scripts/terra_source_collect.py --public-seeds public-urls.json --state /private/source-collection --max-requests 100 --max-seconds 300
```

This takes up to 1,000 supplied HTTPS URLs per batch, deduplicates normalized URLs, checks publisher directives, and scopes collection to the listed paths. A discovered link or redirect has to appear in the seed list to be eligible. Each result is tagged unreviewed and does not infer a location. Track the source's conditions separately from whether the page is publicly readable. Use the next mode for recurring collection under specific path prefixes.

## Run a multi-day campaign

```text
python scripts/terra_source_worker.py --seeds /private/public-urls.json --state /private/terra-campaign --hours 72
```

Use a fresh state directory for this mode. The worker checks the public seed list again every batch and can add relevant same-host links from the documents it fetches. It checks public DNS, TLS and robots on each host, follows at most three link levels, paces requests globally and per host, and keeps a private 2 GiB cache. It stops at the saved deadline or the request or storage limit. It waits between eligible batches when the queue is empty or a source has asked for backoff. Keep the complete seed list when adding sources.

`runner/status.json` reports the saved deadline, batch count, source count, queued URLs, and exported distance clues. `distance-clues.jsonl` contains reported distances with the original link and page or section. Paste a row in Terra's **Search areas → New search area → Import evidence JSON**. The calculator fills the distance and landmark name. Enter a verified anchor coordinate and an uncertainty allowance, preview the result, and save as a private draft. Text with no bounded distance stays a review item.

For a map, use **Estimate a circle from evidence → Marked place on an image map**, select a local screenshot, and identify at least four landmarks with known coordinates. Mark the possible site and enter the blur and landmark error. Terra keeps the image in the browser and calculates the circle from the selected points. The saved draft retains the original source link and method.

On the November 16 campaign, the standalone worker runs under the authorized VPS user's service manager. `systemctl --user status terra-collector-20261116.service` reports current activity. The private checkpoint and outputs are in `~/.local/share/terra-collector-20261116/state`. Stopping and starting the service reuses that checkpoint and deadline.

## Collect across a set of sites

Save a JSON configuration outside the checkout or under its ignored `data/private` folder. Each host entry records the human review of its automation and caching permissions, applicable rights, and the paths actually in scope. A forum is eligible only when its terms and public access permit the planned collection. Use a provenance category of `government`, `academic`, `organization`, `forum`, or `other`.

```json
{
  "seeds": ["https://archive.example.org/public/field-guide.html"],
  "allowed_hosts": {
    "archive.example.org": {
      "kind": "organization",
      "allowed_paths": ["/public"],
      "deny_paths": ["/public/restricted"],
      "permission_note": "Record the permission source and the date you checked it.",
      "license_note": "Record the source rights and any reuse limits.",
      "delay_seconds": 3
    }
  }
}
```

```text
python scripts/terra_source_collect.py --config data/private/source-config.json --state data/private/source-collection --max-requests 20 --max-seconds 90 --max-depth 1
```

Rerun the command against the same state when you want to continue. Run one process per state folder. Completed and skipped URLs remain recorded, and interrupted work resumes with the queued paths. Include robots and redirects in the request budget. A request timeout or server retry interval can defer a URL past the current batch. Stage longer collection as scheduled batches once the source list and initial yield are reviewed.

The collector uses exact HTTPS hosts and configured paths. It checks robots, publisher indexing and retention directives, a minimum per-host delay, and retry windows. It pauses on rate limits and skips out-of-scope redirects. It uses public DNS and TLS, refuses credentials and query URLs, and follows at most three link levels. Each state folder is capped at 10,000 URLs and 512 MiB of registered cached content.

When source permissions change, adjust the allowlist or deny paths. The next manifest reflects the new scope. Add `--prune-out-of-scope` if you also want to remove the corresponding cached records and unused files from the private state folder.

## Review the output

Open `evidence.jsonl` locally. One row contains these main fields.

- `source_id`, `url`, `kind`, and `title` identify the source.
- `excerpt`, `locator`, and `hints` are candidate mentions found through keyword matching. A licensed text PDF supplies page numbers when the optional `pypdf` dependency is available. A PDF worker checks up to 40 pages with a timeout. Image-only maps require manual review.
- `cache_path`, `sha256`, `mime_type`, and `fetched_at` identify the exact file and collection date. The raw files are inert `.blob` files. Do not serve this directory or commit its contents.
- `license_note`, `permission_note`, `discovered_from`, and `publication_state` show the source review and current state. A new record is always `unreviewed`.

Use `title`, `url`, `kind`, `source_id`, `locator`, and an appropriate excerpt when adding a source in Terra. Give the site an estimated center and radius only when the source supports them. Record which map scale, landmark, or other evidence led to the radius. Review sensitivity, land access and permissions separately. Leave private, conflicting or weak clues unpublished. Corroborate distinct source material and field observations before tightening a circle.

## Pilot results

The broader November 16 run started from 34 links. It made 53 requests including robots checks, collected 29 sources (18 web pages and 11 PDFs), skipped four and deferred one. The scanner produced 172 keyword hits, including 57 hits with page locators across eight PDFs. Two PDFs returned no text hits and one PDF parser failed. Separate manual review of the batch and supporting sources produced 10 private Terra drafts with map or route evidence, including three visitor-area buffers. These are selected visitor sites and the sample does not estimate yield across the open web. [Blue Ridge Tunnel operator](https://nelsoncountyva.myrec.com/info/facilities/area_info.aspx?AreaID=14711&FacilityID=14710) · [Mammoth Historic Entrance](https://www.nps.gov/places/mammoth-cave-historic-entrance.htm) · [Snoqualmie guide](https://www.wta.org/go-hiking/hikes/iron-horse-tunnel).

On November 16, 2026, the pilot made two HTTPS requests to the National Park Service. It checked robots and collected one public cave-tour page under an exact-path rule. The private cache held one HTML source and eight candidate mentions. The manifest produced no map positions. This is a check of one source and does not estimate internet coverage, clue accuracy, or the fraction of pages that support a location. [NPS Cave Tours](https://www.nps.gov/maca/planyourvisit/cave-tours.htm) · [NPS ownership terms](https://www.nps.gov/aboutus/disclaimer.htm) · [Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html)
