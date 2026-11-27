# Terra company final report

Ian and Bohdan · BUS 3221 Managing AI · November 27, 2026

Terra is a free underground exploration beta that brings source material, uncertain locations and personal field observations into one map. The current recommendation is to continue a bounded beta while measuring how much work it takes to turn a source into a useful, reviewable search area. The strongest result so far is a working evidence workflow. Demand, discovery accuracy and a profitable business model still need independent evidence.

The complete draft and rehearsal are December 1. The written package, live links, defense materials and individual portfolio are due before class December 3 under the retained course syllabus. This report covers the company. The individual portfolio is a separate deliverable.

## Product and customer task

The project began with editable mapping from cave scans. Ian supplied domain knowledge and original mapping requirements, and Bohdan developed the technical foundation. The later direction addresses a broader task for explorers. A cave may be mentioned in a PDF, a map or a trip report without an entrance coordinate. An experienced explorer needs the clues and a search area, while a contributor needs a place to keep findings, photos and documents privately or submit them for sharing.

The simplified November 27 class release supports accounts, browsing, saved places, private notes and files, source and access links, and karst and terrain layers. Six reviewed source circles now appear directly on Map alongside the public location catalog. Selecting a circle opens its original sources and an explanation of its radius in the same sidebar. Observations require a location and can include a reported visit, photos, orientation, trip notes and attributed rope information. Owners can keep their work private. Public sharing requires review. Original attachments and exact observation coordinates retain their access restrictions.

The source-processing tools retain two ways to estimate a circle. A distance clue uses a known landmark and the route length reported by a source, with an explicit uncertainty allowance. A map screenshot uses at least four landmarks with known coordinates, the image mark and an allowance for blur and landmark error. These tools prepare source-backed drafts for review; their estimation forms are not part of the simplified class navigation. The main map shows the resulting reviewed areas and preserves their original links and methods.

Discover has been removed from the class navigation. The experimental raw LiDAR scanner and its earlier evidence are archived, with the scanner disabled in the simplified beta. This avoids presenting an unvalidated discovery tool as a launch feature. Terrain viewing remains available. The earlier terrain-ranking work and Bohdan's advanced cave-mapping tools remain preserved in the repository; new underground passage drawing is outside the beta priority.

The Karst toggle now uses the USGS 2014 national compilation of carbonate, evaporite and sandstone karst. Within the available northern Shenandoah Valley coverage, it also displays Virginia's mapped sinkhole polygons at closer zooms. The regional source describes nominal 1:24,000 mapping and sinkholes derived from 1-meter LiDAR, followed by editing. Its coverage is partial. These are geology and sinkhole layers, with source links and legends, rather than verified entrance locations. [USGS compilation](https://pubs.usgs.gov/of/2014/1156/) · [Virginia source](https://energy.virginia.gov/gis/rest/services/DGMR/KarstView/MapServer)

## Operating and experiment results

The final November 16–19 crawl finished on its saved deadline and was inspected on November 27. It retained 568 source records, comprising 509 web pages and 59 PDFs, from a campaign starting with 355 URLs. The cache contained 566 distinct content hashes. There were 682 network requests, including robots checks, and 158 skipped frontier records. The crawler saved its progress and survived controlled worker restarts. Its cache occupied approximately 193 MB on the VPS.

| Evidence | Observed result | What remains uncertain |
|---|---|---|
| Source extraction | 2,946 keyword mentions and seven explicit distance clues from 568 retained sources | A mention may be background text. Extraction recall and source-to-circle accuracy were not measured against a manually labeled sample. |
| Source mix | 436 government, 83 organization, 15 academic, 32 other and two forum records | The campaign mainly tested agency and visitor material. Coverage of community discussions is limited. |
| Earlier manual pilot | 29 of 34 supplied URLs collected, followed by ten private drafts from manual review and supporting sources | The ten drafts and seven automated clues come from different processes and samples. Their counts cannot establish comparative accuracy. |
| Blurry map check | A 540-pixel Virginia State Parks map produced a 28 m circle. Its center was 5.03 m from the same mark on the full-resolution georeferenced map. | This checks map alignment. The publisher's map and the landmark error allowance are not independent field measurements. |
| Real raw LiDAR check | 89,545 source points processed in 6.53 seconds. A small crop retained 59,800 points and none of 1,942 examined returns passed the minimum offset. | The two partial-density USGS chunks had no field labels. Zero suggestions cannot establish sensitivity or false-positive performance. |
| Release verification on November 27 | The local full suite passed 349 Python tests and 16 subtests plus 14 JavaScript tests. After final map fixes, 52 focused checks passed. Staged restore, service restart, live browser rehearsal and Linux CI passed. | These results establish the tested software behavior. They do not measure customer outcomes. |

Seven explicit distance clues represent about 1.2% of retained source records. That figure is an extraction count per source in this campaign. It is not the percentage of internet caves that can be located. Several sources may describe the same place, and one source can contain multiple places.

The seven clues point to established visitor destinations, including Blue Ridge Tunnel, Paw Paw Tunnel, Indian Well Cave, Mammoth Cave's Historic Entrance, Mushpot Cave, Crystal Cave and the Timpanogos access trail. Six source-backed visitor-area circles were reviewed and published for the class release through distinct author and reviewer accounts. They represent source interpretation and contain no invented field visits. The Blue Ridge example uses the published 0.63-mile approach from the East Trailhead and an uncertainty allowance to produce a 1.1 km circle. [Nelson County source](https://nelsoncounty.com/explore/blue-ridge-tunnel)

The November 27 catalog refresh provides 540,016 visible entries, including 84,258 cave entries, across OpenStreetMap, USMIN, Wikidata and NPS. The import retained 555,009 source records and grouped 14,993 cross-source duplicates. This catalog is separate from the 568-document crawl and the six reviewed source circles. Its positions and coordinate precision have not been individually reviewed. A source record does not establish a distinct cave, an accurate entrance coordinate, current access or a field-confirmed discovery. Map browsing and search retain links back to the contributing sources.

The historical terrain experiment provides a stronger comparative baseline for one narrower question. On 90 held-out Kentucky squares and 3,393 detected dips, the recorded model comparison increased mean average precision from 0.78 to 0.89 and mean top-10 precision from 0.56 to 0.64 against the mapped sinkhole labels. Those are historical results from the October report, reviewed rather than freshly rerun. The labels concern mapped sinkholes and geography transfer remains a limitation. [Recorded experiment](31-lead-model-pilot.md)

The next source experiment should sample retained documents that yielded clues and those that did not, record manually recoverable clues and review time, and compare the extractor on that same sample. The archived raw LiDAR experiment would need independent positive and negative field outcomes across separate properties before returning to the beta. The current evidence gives no measured lift for that detector over terrain search. [Map source](https://www.dcr.virginia.gov/state-parks/document/data/natural-tunnel-avenza-map.pdf) · [LiDAR source and metadata](https://www.fisheries.noaa.gov/inport/item/67614)

## Finance and management decision

Core access currently has a direct price of $0. The deployed store inspected before the November 27 release work held one account of unknown fixture status, six places, zero notes, zero files, two campaign records and one campaign-visit row. Campaign records and page requests do not establish users acquired, sales or qualified responses. The current company-wide totals for spending, revenue and profit remain unknown because invoices, paid activity and cost allocations have not been reconciled.

Release preparation added explicit demonstration records after that snapshot. The class account contains a private unverified note, an attachment, a planning note and two synthetic raw-return leads. These are test records. The original account and records were preserved.

The editable financial record preserves actual costs as null until their amount, period and Terra allocation are verified. Existing subscriptions and VPS resources were used. The syllabus's required subscription prices do not establish what was paid or the share attributable to Terra. The earlier $900 assisted mapping-service model remains historical. Its assumed labor-adjusted loss of $116.70 per job informed a change in direction and does not forecast this free beta. [Editable finance record](../notes/ian/company-readiness-20261028/cost-and-evidence-record.json) · [Earlier service decision](26-september-29-business-decision.md)

The accompanying workbook recalculates the same monthly model when the scenario or its review assumptions change. Its actual-cost inputs remain blank and its actual cash result stays unavailable until all required amounts and receipts are entered. Case changes, an edited review quantity, true zero costs and missing actuals were checked. [Editable beta financial model](../../../outputs/Terra-Class-Final-2026-11-27/Terra-Beta-Financial-Model.xlsx)

The following editable scenarios expose the cost of producing ten reviewed areas in a hypothetical month. All inputs are planning assumptions. The labor allowance is $25 per hour. Cash cost is the entire allocated monthly cash budget, and the same amount is not charged again under labor.

| Scenario | Cash budget | Minutes per area | Review hours | Cash plus valued review time | Cost per reviewed area |
|---|---:|---:|---:|---:|---:|
| Small workload | $25 | 6 | 1 | $50 | $5.00 |
| Moderate workload | $75 | 24 | 4 | $175 | $17.50 |
| Large workload | $150 | 60 | 10 | $400 | $40.00 |

Review hours equal ten areas multiplied by minutes per area divided by 60. Total economic cost equals cash budget plus review hours multiplied by $25. At the current core price, monthly core revenue is zero in all three scenarios, so modeled cash results are minus $25, minus $75 and minus $150. A positive cost cannot be covered by more free accounts alone. Advertising, memberships or paid services remain untested possibilities and contribute zero revenue to this model.

Continue the beta through a bounded evidence review. The immediate investment is converting the existing cache into useful examples and recording review effort. Run another large crawl only after identifying a source class or extraction change likely to increase useful output. A 568-record cache with seven extracted distances makes review quality and missed clues a more consequential uncertainty than additional page volume.

## Consequential changes and repairs

| Failure or challenged assumption | Change and evidence |
|---|---|
| A packaged app omitted a module required for startup | The file-layout failure was reproduced, the packaging list repaired, and Linux checks now start the packaged app. |
| Canceling a terrain job could leave a private grid after its worker completed | Staged output and active-run checks were added with regression cases for deletion during fetch and disk staging. |
| An approved attachment could expose GPS metadata or its original filename | Shared photos are rendered as new JPEG copies with generic filenames. Tests cover metadata removal, direct access and private originals. |
| Approved content lacked an owner withdrawal path | Withdrawal hides published records and preserves other contributors' private work. Tests cover withdrawal and retained ownership. |
| Account export omitted newer records and private drafts lacked deletion | Export now includes owned evidence records and owners can delete private drafts. Account-wide deletion remains unavailable. |
| Map tiles failed during browser rehearsal | The map URL was aligned with the allowed tile host and tile requests send the site's origin as referrer. The live map was checked after deployment. |
| General cave mentions crowded out later location text | The collector now prioritizes landmark-and-distance text. A route-table format missed by the first parser was added and retested using the Blue Ridge source. |
| Every PDF could be treated as readable text | Timeout or parser failures retain a manual-review status and source link. Seven PDFs timed out, one failed to parse and three produced no text hits in the final campaign. |

The tested workflow improved recoverability and traceability. No customer-time saving or false-location rate has yet been established. The strongest assumption change is that more collected pages automatically produce a useful location catalogue. The campaign shows that extracting, interpreting and reviewing source evidence consumes a separate step.

## Responsibilities and remaining course evidence

Ian's established role is domain and product judgment, with Bohdan's technical work preserved in the repository. Claude Code contributed to earlier implementation and reviews. Codex developed, integrated and tested later features. Claude Code authentication remained expired when checked on November 27, so the later independent reviews were performed by Codex. Ian reports the professor approved his delegated workflow. That clarification governs the project and introduces no extra personal Claude exercise.

Account identity, places, observations, campaigns and files use the app's persistent records. Code, experiments and version history live in GitHub. Raw source caches, credentials and private location data remain outside public commits. The finance record links verified evidence and keeps unsupported amounts unknown. The operator handles publication decisions, access restrictions, support, data requests and recovery. Owners control sharing of their private work. A reviewable source link never establishes permission to enter a location.

The class release uses a temporary HTTPS hostname. Password-reset email remains disabled. Staged restore recovered records and attachment bytes, and a service restart retained the test journey. A snapshot and previous release were retained for recovery. Stable hosting, actual recovery-mail delivery and support responsibility still need completion for a broad launch. The local $19 checkout exercise is fictional and its acceptance as the course's test-payment demonstration is unconfirmed.

The available records do not establish the required eight customer conversations, three intended-user trials, an actual outside-team journey test or delivered acquisition results. Ian deferred real feedback. This package preserves that gap and the engineering evidence already obtained. Any activity completed elsewhere should be added with its actual source and date. The founders' agreement and confirmed financial records also need reconciliation with the final package. [Earlier company evidence review](35-company-readiness-2026-10-28.md)

## Live defense and submission

Use the current temporary HTTPS link and the separately supplied demo credentials. [Open Terra](https://runner-instrument-mean-reported.trycloudflare.com/)

Start on Map. Open Blue Ridge Tunnel east approach from the source circles, show its 1.1 km search radius and open the original source. Explain that the circle is an estimate. Sign in to the class account and show the private observation and attachment; add a location, note or photo if time permits. Refresh to show persistence. Original files and exact observation coordinates stay private. Owners can separately submit a generalized location and optional sanitized photo copies for publication review.

Search the public catalog for a familiar visitor destination, show its source and access information, and save it. Open Saved to confirm the result. Finally, edit the planning note in Notes, save it and refresh. If asked about geology, briefly enable Terrain and Karst, then show the source legend and the limits of the partial Virginia layer. Keep the live defense on this everyday workflow; the archived discovery experiments are supporting evidence only.

A manageable live software modification is to change a map filter label or a private-observation form label, run its relevant check, and refresh the app. Each founder should explain a contribution and the reason for that change. Choose the modification during rehearsal and keep a verified copy for recovery.
