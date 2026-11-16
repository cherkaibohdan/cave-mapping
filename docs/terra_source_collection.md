# Terra source collection

The collector turns approved public documents into a private queue of clues. It keeps the original source link, cache checksum, source type, and short excerpts with locators. A person reviews what the source supports and creates the estimated circle through Terra's search-area form. Use the original link for public attribution and keep the local cache private.

## Start with a small source list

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

The collector requires exact HTTPS hosts and reviewed path prefixes. It checks robots, publisher indexing and retention directives, a minimum per-host delay, and retry windows. It pauses on rate limits and skips redirects outside your reviewed paths. It uses public DNS and TLS, refuses credentials and query URLs, and follows at most three link levels. Each state folder is capped at 10,000 URLs and 512 MiB of registered cached content.

When source permissions change, adjust the allowlist or deny paths. The next manifest reflects the new scope. Add `--prune-out-of-scope` if you also want to remove the corresponding cached records and unused files from the private state folder.

## Review the output

Open `evidence.jsonl` locally. One row contains these main fields.

- `source_id`, `url`, `kind`, and `title` identify the source.
- `excerpt`, `locator`, and `hints` are candidate mentions found through keyword matching. A licensed text PDF supplies page numbers when the optional `pypdf` dependency is available. A PDF worker checks up to 40 pages with a timeout. Image-only maps require manual review.
- `cache_path`, `sha256`, `mime_type`, and `fetched_at` identify the exact file and collection date. The raw files are inert `.blob` files. Do not serve this directory or commit its contents.
- `license_note`, `permission_note`, `discovered_from`, and `publication_state` show the source review and current state. A new record is always `unreviewed`.

Use `title`, `url`, `kind`, `source_id`, `locator`, and an appropriate excerpt when adding a source in Terra. Give the site an estimated center and radius only when the source supports them. Record which map scale, landmark, or other evidence led to the radius. Review sensitivity, land access and permissions separately. Leave private, conflicting or weak clues unpublished. Corroborate distinct source material and field observations before tightening a circle.

## Pilot result

On November 16, 2026, the pilot made two HTTPS requests to the National Park Service. It checked robots and collected one public cave-tour page under an exact-path rule. The private cache held one HTML source and eight candidate mentions. The manifest produced no map positions. This is a check of one source and does not estimate internet coverage, clue accuracy, or the fraction of pages that support a location. [NPS Cave Tours](https://www.nps.gov/maca/planyourvisit/cave-tours.htm) · [NPS ownership terms](https://www.nps.gov/aboutus/disclaimer.htm) · [Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html)
