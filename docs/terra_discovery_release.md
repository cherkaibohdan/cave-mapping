# Terra discovery · November 16, 2026

## Show this in class

1. Open the local Terra preview and sign in. In **Map**, switch on **Karst** and show an existing public visitor site with its source and access information.
2. Open **Search areas** from the top navigation. Show one fictional search area as a circle. Open **Source evidence** and point to the original link, where the claim came from, and how the radius was estimated. Label the example as fictional.
3. Open the area's private observation. Show a required location, a trip note, and optional orientation or reported rope sections. Refresh the page to show it persisted. Explain that public sharing goes through an independent reviewer and keeps the exact user coordinates private.
4. Open **Discover → Review raw-return evidence → Try synthetic example**. Click a lead and show the points below the locally fitted surface. For a demo that uses the independent scanner's actual output, run the detector fixture command first and import its generated JSON on that screen instead. End with “These are places to investigate. We still need independent field checks.”

To start from the branch, install the public app requirements, point `TERRA_DATA` at a fresh private folder, set `TERRA_ORIGIN=http://127.0.0.1:8818`, `TERRA_OBSERVATIONS=1`, and `TERRA_RAW_EVIDENCE=1`, then run `python apps/public_explore/server.py --port 8818`. Both experimental features default off. Create a disposable demo account with fictional records. Leave the class demo data outside Git.

## What each tool does

- **Source collection.** Collect from reviewed exact hosts and paths, with a private cache and a durable queue. Each run is bounded and can resume later from the same private state folder. Review source permissions and suggested excerpts before using them. Paste one reviewed item from `evidence.jsonl` into **Import evidence JSON** on a new search area. The form fills citation fields. You supply or import a separate location estimate, then save privately. [Collector guide](terra_source_collection.md).
- **Radius estimate.** In a new search area, link the source and open the estimator. Choose map controls and a marked location on a local screenshot or enter a reported distance and a verified landmark. The draft records its method and source. In a check on a 540-pixel copy of Virginia's Natural Tunnel State Park map, the computed center was about 5 m from the same symbol on the full-resolution georeferenced map, inside the 28 m circle. This measures agreement with the publisher's map. [Virginia State Parks map](https://www.dcr.virginia.gov/state-parks/document/data/natural-tunnel-avenza-map.pdf).
- **Raw LiDAR.** Draw a small area in Discover and download its bounds. Scan locally with classified LAS/LAZ and verified vertical metadata, then import the private evidence JSON. Terrain hillshade and regional karst remain available as visual context. The scanner uses classified ground from the point cloud and does not weight geology or calibrate a probability. [Raw detector guide](terra_raw_detector.md).
- **Community observations.** Exact locations, original files and saved extracts are available to the owner. Submitting for review lets the reviewer see the submitted record. Public search areas need a shareable citation and a radius of at least 250 m. Public observations show a conservatively coarsened circle and, with separate consent, a scrubbed photo copy. The reviewer checks the content and access restrictions before approval. Private documents and exact points stay out of the public record. Field explanations and trips are attributed reports. Owners can withdraw.

## Train and check the ranker

Use independent field outcomes tied to each raw detector batch. The manifest schema is `1` with a `properties` list. Each entry has `property_id`, `partition` (`train` or `holdout`), `batch` and `labels` (paths relative to the manifest). Each labels file supplies `basis: "field_review"`, the detector batch's exact `run_id`, and a `labels` object mapping site IDs to `confirmed_target`, `confirmed_non_target` or `unknown`. Start with at least two training properties and one held-out property. Fix the holdout and review budget before training.

Run `python scripts/terra_raw_rank.py private-manifest.json --budget 5 --output private-result.json`. Compare the mechanical and trained rankings by reviewed outcomes at the same budget. Keep unvisited or ambiguous candidates unknown. The report does not estimate how many real caves the candidate generator missed. Synthetic checks verify the pipeline. No field-trained model is shipped.

## Release status

The branch is a demo and review candidate. The live collection pilot processed one official NPS page and found eight candidate excerpts. A separate official USGS PDF was cached for private review, but the parser rejected it at its security limit. No coordinates were assigned. Reviewers can open the original when extraction fails. [NPS cave tours](https://www.nps.gov/maca/planyourvisit/cave-tours.htm) · [USGS fact sheet](https://www.usgs.gov/publications/sinkholes).

The raw scanner processed a real USGS crop and flagged zero candidates. Generated fixtures exercised positive suggestions, negative examples and actual LAS and LAZ inputs. The real crop had no field labels. [Raw scanner results](terra_raw_detector.md).

Before cutover, verify the stable HTTPS and recovery-mail target, back up current storage, complete a staged recovery drill and review the staged features. The highest-value field test is a permission-cleared, labeled set covering separate properties with both genuine targets and plausible false positives. [November 15 launch checklist](terra_launch_readiness.md).
