# Terra current state · November 27, 2026

The class release integrates the earlier development branches while retaining Bohdan's work. The public app serves Search areas, the circle estimators and private raw-return review. Six reviewed visitor planning areas are public. Source links, methods and seasonal access notes are retained. Class demonstration records are explicitly labeled and provide no customer or field outcomes.

The completed November 16–19 crawl retained 568 sources, including 59 PDFs, and seven explicit distance clues. The next experiment is review of the existing cache. The November 27 verification passed 349 Python tests plus 16 subtests and 14 JavaScript tests. Staging recovered notes, source areas, an original private attachment and raw evidence from a copied database/files backup. An actual service restart retained the workflow.

The original live data was backed up before cutover, and prior releases remain available. Recovery-mail delivery and a stable hostname remain launch gaps. Claude Code's login is expired. Independent Codex review reproduced and repaired missing evidence in account export and missing private-draft deletion. The final visual check also found and repaired a basemap address mismatch. [Current class report](terra_class_final_20261127.md).

## November 15 audit

The November 16 branch adds [search areas, independent raw LiDAR scanning, and source collection](terra_discovery_release.md).

The authorized repository fetch confirmed Bohdan's public polish at `22c1b01`, the existing sales rehearsal at `f8e7d1c`, and remote main at `94622c5`. Branch `codex/raw-evidence-launch-20261115` starts at `f8e7d1c`. The old Windows lead-review checkout remains on `10995ad`.

The production tunnel and app service were active on the authorized VPS. The release directory was `de47e349`. Public home, health and anonymous session responded 200. The anonymous session reported password recovery disabled. Discover's lead-status route and the sales configuration route returned 404 on that release. The public address uses a temporary tunnel. [Public map](https://runner-instrument-mean-reported.trycloudflare.com/).

| Area | Evidence from this session | Remaining limit |
|---|---|---|
| Accounts, map, saved places, notes | Local browser signup, search, public site access/source and save, private note and Discover entry. | Engineering rehearsal with disposable accounts. |
| Files, recovery and backup | Full suite tested file validation, direct file ownership and access, restart, SQLite plus attachment restore, and password reset using a fake mailer. | Actual mail delivery is disabled on the deployed release. The local browser file picker was outside this walkthrough. |
| Terrain Discover | Bounded public USGS scan completed at 3 m, returned two leads and served hillshade and GPX. Synthetic regression coverage includes owner isolation, unavailable data, review and private place creation. | One public area. Neither discovery validity nor real Gaia import performance was measured. |
| Marketing | Existing workflow tests covered audience/offer revision, review, image/copy export, and simulated/real bookkeeping. Deployed store aggregates were read without fetching record contents. | Two lifetime campaign page requests, zero responses and zero qualified responses in that store. Page requests are not unique people or sources of revenue. |
| Onboarding and support | Earlier sales rehearsal remains on the branch and still passes its tests. | Real peer failure/retest and production support ownership are unverified. The public release lacks the local sales rehearsal. |
| Release and recovery | Baseline package layout reproduced a missing catalog module. Corrected layout starts from just the packaged files. Terrain cancellation reproduced and fixed a private artifact leak to local disk. | Production cutover and rollback drill against an isolated copy of live storage remain review items. |
| Raw-return evidence | Private opt-in import, three plots, durable review, and owner-only field-list export. Browser verified synthetic import and persistence after server restart. Isolated API checked precomputed GPX/GeoJSON, authorization and exclusion rules. | Ryan's source and original samples are missing. No real detector run or field accuracy was measured. |

## Source inventory

Verified all 18 entries in the Drive execution manifest. The separately downloaded complete context matches the archived copy byte for byte. The four Downloads ZIPs match one another. The supplied HANDOFF.md and standalone image match the originals in the Drive package. The private Gaia export has 29 waypoints, 16 tracks, and zero routes. It was never imported into a public map.

Read the full execution context, original handoff and all seven sheets. The sheets contain clustered and single-return examples, creek exclusions, filtered steep-terrain examples, and missed reference sites. The standalone image's reported returns and separate passes need original metadata for verification. The legacy figures do not establish detector performance or field outcomes. No matching detector code, labels CSV, model or original point sample surfaced in the archives, connected Drive search, authorized VPS filename search, or existing checkout. Class 7 is low noise in the USGS scheme. [USGS LiDAR classification table](https://www.usgs.gov/ngp-standards-and-specifications/lidar-base-specification-tables).

## Run the preview

Use the existing public-app dependencies and a fresh private data folder. Set `TERRA_RAW_EVIDENCE=1` and `TERRA_ORIGIN=http://127.0.0.1:8817`, then run `python apps/public_explore/server.py --port 8817`. Sign in, open Discover, choose **Review raw-return evidence**, and select **Try synthetic example**. The working local address is [Terra preview](http://127.0.0.1:8817/). Keep private data out of Git.

The [import specification](terra_raw_evidence.md) defines the exact data that can be supplied once Ryan's output is available. The [launch-readiness record](terra_launch_readiness.md) ties the remaining decisions to observed results.
