# Public source pilot — 2026-10-19

A small offline collector for a curated source manifest. It saves evidence for human review and nothing else. It is not part of the Terra app. It does not write to the app database, import records or publish them, and it does not crawl. Standard-library Python only.

```sh
python collect.py --manifest sources.json --output /private/staging/path [--refresh]
python -m pytest test_collect.py -q      # or: python -m unittest test_collect
```

Write output outside the repository; there is no ignore rule for it. Records include extracted page text for internal review only. That text is not public app content.

The actual October 19 collection and source/accuracy limits are in [REPORT.md](REPORT.md). Run from the repository root with `python notes/ian/public-source-pilot/collect.py --manifest notes/ian/public-source-pilot/sources.json --output /private/staging/path`. The tracked manifests and checkpoints retain the work; raw source bytes and the local PDF library remain outside Git.

## Manifest

```json
{"sources": [{
  "id": "maca-directions", "place_id": "mammoth-cave", "kind": "visitor_information",
  "url": "https://www.nps.gov/maca/planyourvisit/directions.htm",
  "publisher": "National Park Service",
  "reuse": {"status": null, "terms_url": null, "note": null},
  "access": {"classification": null, "note": null},
  "download": false,
  "source_date": null,
  "coordinate": {"original": "...", "lat": null, "lng": null, "datum": null, "role": null,
                 "accuracy_m": null, "method": null, "assertion_text": null}
}]}
```

- `kind` must be `visitor_information`, `map`, `reuse_terms` or `historical_map`. Unknown values stay `null` and are never guessed.
- `source_date` is optional. Set it only to a date the document itself states. The retrieval time is stored separately as `retrieved_utc`, and the HTTP `Last-Modified` header as `http_last_modified`. Neither is treated as a publication date. HTML date `<meta>` tags are listed in `declared_dates`.
- A manifest may contain at most 100 sources. Larger manifests are refused, not truncated.

## Rules enforced

- **Allowed URLs.** Only explicit manifest URLs over HTTP(S) on these hosts: www.nps.gov, home.nps.gov, npgallery.nps.gov, www.usgs.gov, pubs.usgs.gov and www.dcr.virginia.gov. The collector rejects credentials, non-default ports, other schemes (data:, file:, …), fragments, `..` traversal (including encoded), backslashes and whitespace. A resolved address that is not public is also rejected.
- **Redirects.** At most five, and every hop must stay on the same host. Off-host redirects and HTTPS→HTTP downgrades are rejected.
- **robots.txt.** Checked before every request, including each redirect hop. A 404/410 means no rules. Any other failure, including 401/403/5xx, counts as disallowed. Crawl-delay is honoured. A denial is recorded as `restricted` and is never bypassed.
- **Request pacing.** Requests run one at a time, at least 0.7 s apart, with a 20 s socket timeout and a 20 MB per-file cap. 429/503 get two short retries. A `Retry-After` longer than 30 s fails the source instead of waiting.
- **Binary assets.** A binary is retained only for a PDF with `download: true`, `kind` `map` or `historical_map`, and `reuse.status` `public_domain` or `permitted`, and the bytes must start with `%PDF-`. Other binary-looking URLs (pdf/gpx/kml/geojson/images/js/…) are not requested; they are recorded as `metadata_only`. If an HTML-looking URL returns a binary type without permission, the collector closes the response unread.
- **HTML pages.** Bytes are saved, then `<main>` text is extracted (or body text minus nav/header/footer/aside/form). On-host PDF/GPX/KML/GeoJSON links are listed as `candidates` with `accepted: false` and `reuse_status: null`. Candidates, images, scripts and tiles are never fetched.

## Coordinates

- **Original values kept.** `original`, `datum`, `role`, `method` and `accuracy_m` are kept exactly as supplied. A `null` accuracy stays `null`. The collector does not infer precision from decimals, and no radius is ever produced.
- **Classifications:**
  - `deliberately_obscured`: `role` or `method` is `deliberately_obscured`. Geometry is null.
  - `georeferenced_estimate`: needs a valid point, a non-empty `method` and a positive `accuracy_m`.
  - `historical_map` without those controls: `unknown`, with null geometry and `needs_georeferencing`.
  - `reported_coordinate_unknown_accuracy`: any other valid point.
  - `unknown`: no valid point.
- **Assertion check.** `assertion_text` (and `original`, if given) must appear in the saved HTML's visible text, compared case-insensitively after whitespace is collapsed. Otherwise the result is `needs_review`. PDFs and unfetched sources are `not_checked`. A match means the text appears in the page. It does not mean the coordinate is accurate.

## Output

| Path | Contents |
|------|----------|
| `evidence/sha256/ab/<sha256>` | Accepted response bytes, content-addressed |
| `sources/<id>.json` | One record per source id: source/final URL, retrieved UTC, `Last-Modified`, content type, hash, byte count, rights/access as supplied, extracted text, candidates, coordinate, `previous_snapshots` |
| `places.json` | Records grouped by `place_id`, with `source_documents` counted separately from `duplicates` |
| `checkpoint.json` | Counts (requested, fetched, cached, duplicates, failed, restricted, metadata_only, unknown_coordinate, assets_retained) and one short status per source. Rewritten after every source. |

Every record has `staging_only: true`, `publication_approved: false` and `internal_only: true`.

- **Reruns.** A rerun reuses any existing snapshot whose hash still verifies (`cached`). `--refresh` refetches. Old evidence is kept and listed in `previous_snapshots`. A failed refresh never replaces an accepted snapshot.
- **Duplicates.** Matched by source `id`, or by canonical URL: host lowercased, and only `utm_*`, `gclid`, `dclid`, `fbclid`, `msclkid`, `mc_cid`, `mc_eid`, `_ga` and `_gl` removed. Other query parameters are kept.

## Not done

There is no PDF text extraction, so PDF coordinate assertions stay unverified. Rights are not judged automatically. The collector does not crawl, use API keys or fetch candidates. Its timeout applies per socket operation rather than per request. The tests use a fake transport only: no real network request was made while building this.

## Narrow seed repair

`repair_seed_references.py` is a separate local-operator tool for the six existing owner-less public seeds. Its default dry run requires the original and corrected seed files and an absolute database path. Applying requires that exact saved plan, makes an integrity-checked backup, and rechecks every original row/version before updating all six or none. Modified, owned, withdrawn or nonempty-geometry places are refused. It never changes users, notes, files, sharing or publication status. Do not use it as a general importer or override a conflict.

It locates the app in an ordinary checkout. On a standalone VPS operator-tool directory, explicitly set `TERRA_PUBLIC_APP` to the authorized current app directory. Keep its database and backups private. Root independently verifies the operator path and deployment evidence; this is not a beta-user feature.
