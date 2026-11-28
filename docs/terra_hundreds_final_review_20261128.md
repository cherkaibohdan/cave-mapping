# Final independent review — November 28, 2026

**Result: no launch-blocking issue found in the reviewed payload or runtime diff.**
The combined candidate file and runtime files were read without modification.
The reviewed payload SHA-256 is
`c0d77d2b1584d552a92c05301d2159401dd1134e47ae8c2ca878cc10b4b87ddc`.

## Public data and provenance

- Independently scanned all 3,007 candidate records and 10,553 source entries.
  No unexpected payload/source fields, source credentials, email addresses,
  contact phone fields, local private paths or raw source-property dictionaries
  were found. Reviewed adapters use explicit public-field selections.
- All 3,007 display names and primary source identifiers are unique. The GSI,
  BRGM, Lazio and US batches refer to separate geographic regions, avoiding
  cross-inventory duplication in this release. The 29 US records were separately
  checked against the existing 33: no shared identities or overlapping circles.
- **Identity limitation:** eleven pairs share a stripped base name and rounded
  center under different catalogue IDs: four GSI, one BRGM and six Lazio pairs.
  The source may describe duplicate surveys, aliases, separate entrances or
  genuinely distinct cavities in the same coarse cell. These were not silently
  merged. Report 3,007 **source-record circles**, not 3,007 independently confirmed
  physical caves. This is a nonblocking data-quality uncertainty.
- All methods distinguish source precision, published square-cell aggregation
  or chosen visitor-site buffers from verified entrances or confidence intervals.
  GSI unknown precision and BRGM private/centroid/unbounded records are excluded.
  Source-derived access uncertainty remains Unknown. The US closure notes retain
  actual operator restrictions and disclose ambiguous seasonal information.

## Completeness

- A fresh independent GSI count query returned 684 caves, matching all 684 cached
  raw features; 588 pass the bounded-precision filter. No silent first-page loss.
- Lazio's `numberMatched`, `numberReturned`, `totalFeatures` and cached feature
  count all equal 2,149. The adapter rejects incomplete counted exports.
- BRGM uses complete departmental CSV distributions, with accepted/excluded
  counts in the saved manifest. US GIS responses are below their 2,000-row query
  limits and the builder rejects a reported transfer-limit truncation.
- Compact API pagination keeps the previous owner/moderator visibility predicate,
  stable sort and sentinel-row next-page calculation. The owner field is a
  Boolean, not an account identifier. Source excerpts remain removed for guests.
- The client now requests 1,000-row compact pages and can load 15 pages; this covers
  the 3,040-row staged total. Detail fetches preserve original source links and
  location methods. The preexisting 750-circle drawing cap remains; zoom/search
  narrows the displayed map. This release is not an unlimited inventory browser.

## Import and checks

The raised 5,000-record operator-import limit still requires explicit publication
review and a different existing administrator. Private creation retains its 300
limit; deleted authors are rejected. Imports remain atomic, name-idempotent and
non-overwriting. No new interactive publication bypass was found.

Reviewed actual saved checks include the full 448-test Python run (plus 16 subtests),
16 focused US tests and independent compact/UI tests. The root also reports the
staged 3,040-row count and all 3,007 new source/radius/access round trips passing;
those staging measurements were not independently rerun by this reviewer.

Independent evidence: workspace `work/terra-hundreds-20261128/` contains
`independent-combined-privacy.json`, `independent-gsi-count.json`, the original
source snapshots, source/coordinate reviews and actual test logs. Evidence was
retrieved and reviewed November 28, 2026. This review made no production changes.
