# Regional source-yield test — 2026-10-19

The first measured batch supports a useful **regional cave catalogue**, but does not yet demonstrate a broad urban-exploration catalogue or user demand. It produced **64 named site candidates**, plus **one separate unverified forum lead**. **26 candidate records have private review points: 8 approximate NPS map points and 18 unverified contributor points.** Nothing was added to the public app.

The review view and full evidence are local, outside Git: `outputs/Terra-Data-Pilot-2026-10-19/`. Its `index.html` works with local assets and makes no external map requests. `pilot.json`, `catalogue.csv`, `review-points.geojson`, `source-register.json` and `retrieval-checkpoint.json` preserve the result. Raw source files remain in the separate research scratch folder. The committed checkpoint contains counts and source URLs, without location coordinates or raw documents.

## Scope and denominator

The pilot is Lava Beds / Medicine Lake and the connected Klamath Basin: west −122.5, south 41.0, east −121.0, north 42.5. Four already-retained NPS maps and an unusually detailed historical report justified this region before counting results. Most cave yield is in northern California; the southern Oregon yield consists of historical/institutional tunnel records. This is not representative coverage of the United States.

**96 distinct source URLs were logged**, of which **87 were retrieved or read**, including **4 map assets reused from the earlier collection**. Nine were unavailable or stopped at preflight. These are URL counts, not 96 independent publications. The catalogue uses **71 contributing URLs, grouped into 32 document/dataset sets**: the 1990 report's HTML chapters are one publication, and GrottoCenter's entrance responses are one dataset. Search result snippets and Claude's summarized API samples are not additional measured locations.

## Actual yield

| Measure | Result |
|---|---:|
| Raw source mentions incorporated | 101 |
| Named site candidates | 64 |
| Additional forum lead, existence unverified | 1 |
| Additional mentions linked to existing candidates | 36 |
| Site/system groups after two explicit connections | 61 |
| Independently verified unique physical systems | Unknown |
| Approximate NPS map points | 8 |
| Unverified contributor points | 18 |
| Source-supported area geometries | 0 |
| Named candidates without position | 34 |
| Named candidates with position withheld | 4 |
| Possible-duplicate pairs, unmerged | 3 |
| Ground-verified point accuracy | 0 |
| Current visitor metadata assessed eligible | 23 |
| New public publications | 0 |

The 61 groups are an accounting adjustment, not a survey result. The [current NPS cave list](https://www.nps.gov/labe/planyourvisit/caving.htm) explicitly links Labyrinth/Lava Brook/Thunderbolt and Hercules Leg/Juniper. Sentinel's upper and lower entrances are one named cave. Other physical connections and aliases may remain unresolved. Two GrottoCenter Mammoth-named records have uncertain identities, and Bobcat/Orange Tape share an exact coordinate; candidate names therefore cannot be presented as 64 proven distinct cave systems.

Category yield is **43 supported lava-tube candidates, 18 cave records whose subtype remains unresolved, and 3 tunnels**. There are **zero accepted burial-catacomb or underground storm-drain destinations** in this batch. Catacombs Cave is a lava tube. Irrigation tunnels and open drains were not relabelled as storm drains. A public county storm-drain GIS service was discovered, but our robots preflight did not permit retrieval; its feature count and contents remain unknown. Contractor claims about thousands of structures are not thousands of useful exploration places.

## What each batch added

1. **Current official pages: 23 named destinations.** The page says 24 caves, but its linked list yields 23 distinct names; the discrepancy remains explicit. As read on 2026-10-19, its 2026-10-16 closure list contains six names. Permit and closure status is dated; historical descriptions do not override it.
2. **[USGS Bulletin 1673 (1990)](https://npshistory.com/publications/geology/bul/1673/contents.htm): 20 additional names**, bringing the set to 43. Actual chapter bodies were retrieved, rather than relying on a contents-page extraction. Examples include Arch, Doc Yock, Prohibition, Bearpaw, Silver and Post Office. Room names, collapse trenches, natural bridges and broad flow headings were not counted as independent caves. Current access and numeric positions for the additions remain unresolved.
3. **[GrottoCenter anonymous regional API](https://api.grottocenter.org/api/v1/geoloc/entrances?sw_lat=41.0&sw_lng=-122.5&ne_lat=42.5&ne_lng=-121.0): 21 original entrance records and their 21 full detail responses.** Three reviewed name overlaps were linked, adding 18 candidate names, two with unresolved identity. Eighteen coordinates remain visible for private review; Crystal Ice and the two uncertain Mammoth records are withheld. All returned positional-precision fields are null. Completeness scores are not accuracy estimates; default hazard flags are not proof of safe conditions or permission.
4. **Three documented tunnel candidates:** the [A/Main Canal tunnel in a 1907 Reclamation photograph and OHS history](https://www.oregonhistoryproject.org/articles/historical-records/klamath-project-canal-amp-tunnel/), [Oregon Tech campus tunnels in an announcement dated 2011-04-29](https://www.oit.edu/news/oregon-tech-family-weekend-may-21-22), and the [Tulelake Tunnel in a 2013 water-board order](https://www.waterboards.ca.gov/northcoast/board_decisions/adopted_orders/pdf/2013/130613_13_0029_Tulelake_NPDES.pdf). These have existence evidence, not surveyed routes or present public entry permission. No entrance point was invented. Sheepy Ridge is retained as a tentative alias, not an independently verified second tunnel.
5. **Older/obscure corroboration: zero additional accepted names after those batches.** [Brian Hall's archive](https://beej.us/labe/cavemaps.html) supplies four already-known map subjects. The scanned [Peck paper in the vulcanospeleology proceedings](https://vulcanospeleology.org/sym01/ISV1x07.pdf), the 1937 Skull Cave map, 1963 base map and redacted Fern heritage form add history or corroboration. The Peck first page and Fern redaction were visually inspected. The earlier attribution to NSS Bulletin 35(1) is unverified and is not used as the paper's confirmed citation. The NSS file and 1936 map exceeded this batch's size cap.

The [original public Klamath Falls discussion](https://www.reddit.com/r/KlamathFalls/comments/12r3f3t/famous_klamath/) supports one broad, unverified downtown-passage lead. It does not establish a route. Private-business entry directions were not retained, and the city centre was not substituted for an entrance.

## Positions, rights and public display

Eight points were digitized from the named cave symbols on the original georeferenced NPS park map: Balcony, Boulevard, Big Painted, Symbol Bridge, Merrill Ice, Skull, Valentine and Heppe Ice. Four embedded control pairs reconstruct successfully. That checks the transformation, **not ground accuracy**. Original PDF positions, source hash, derivation, point role and null metric accuracy are retained. These are approximate map POIs, not surveyed entrances. The regional and Cave Loop images are not themselves underground route surveys.

The 23 current official visitor entries are candidates for public factual pages with dated access labels; this assessment does not approve all their possible coordinate sources or images. The remaining 41 named candidates require further review. Closure or unknown access alone does not remove factual metadata. Four positions are withheld: Fern's deliberate source redaction, protected/conflicting Crystal Ice information, and two uncertain identities. None is reconstructed from an obscured source. Fern and Crystal names remain searchable.

The [current GrottoCenter Swagger](https://api.grottocenter.org/api/v1/swagger.yaml) declares **CC BY-SA 3.0**. Independent linked-document rights remain separate. Claude initially called the wiki footer's CC BY-SA 4.0 a competing data license; reading the actual terms body showed that it does not establish such a conflict—the footer licenses wiki text. The API's license catalogue includes several document licenses; that does not establish each cave record's license or upstream origin. Attribution and source provenance must survive any later publication. The leader-only full database export was not accessed; the anonymous regional endpoint was sufficient for this test.

OSM and Wikidata were researched as reusable structured sources, but **their summarized/transcribed sample rows were excluded from the measured pilot**. Claude's Overpass count contradicted its row list, and root could not retrieve permitted raw responses in this batch. This is an unresolved source, not evidence of zero regional OSM data. [USGS confirms that GNIS cave entries are not publicly available](https://www.usgs.gov/faqs/why-are-there-no-entries-caves-geographic-names-information-system-database); that withheld inventory was not pursued. No accounts, restriction bypasses or public bulk publication occurred.

Complete copyrighted PDFs, archive scans and forum text are not redistributed in the review output. Factual paraphrases, source links, structured-data terms, document rights and public-map eligibility remain distinct. Only the NPS public-domain background map is packaged with the view.

## Assessment and stopping point

**Analyst assessment:** there is enough real material to build a useful Lava Beds trip-research catalogue, provided the remaining current visitor destinations are located and access is kept current. The 20 historical additions are valuable research depth, but are not 20 immediately usable trips. The generic cave records and the three infrastructure tunnels contribute much less current beta usability than their raw count suggests. The batch does not support marketing Terra as a comprehensive urban tunnel/storm-drain database.

The return from extra Lava Beds archive browsing is already declining: the later personal-map and older-map batch repeated known names and yielded no additional accepted points. A 1959 Knox/Gale paper, cited by Peck, is a future lead; its reported inventory total was not counted as recovered records. **The next highest-value step is to locate and verify the remaining 15 current visitor-listed caves**, rather than add another large pile of unlocated historical names. Actual user demand, willingness to pay and field reliability remain untested.

Claude Code ran in an isolated VPS research directory and produced the draft importer, tests and leads. Root retrieved originals, excluded unverified summary rows, corrected licensing and grouping claims, and added regression coverage. The adapted staging tool's 11 checks pass; the actual pilot was also checked for count consistency, retained provenance and coordinate withholding. The stable deployed app, accounts, campaigns and advanced mapping tools were untouched. Ian needs to provide nothing to inspect this result.
