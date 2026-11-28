# Source-circle expansion — 2026-11-27

Prepared **27 new, source-linked planning areas** for the existing Map: **15 map-read areas and 12 route-based areas**. Added to the six previously reviewed areas, this would give **33 public areas**. This preparation did not publish records or change the production database; the lead agent reviews and imports the final batch separately.

The batch is a bounded review of the saved crawl, supplemented with primary maps and landmark metadata. It does not assign invented confidence radii to the 540,016 catalogue points, claim that circles contain surveyed entrances, or claim field visits.

## Useful missed clues

The existing distance reader recognized walking headings but missed explicit driving headings such as the NPS visitor-center distances. It now also accepts `drive`, `driving` and `by car` in surface-route patterns. It still rejects underground lengths, distances without named landmarks, unbounded distances and out-of-range routes.

The same **568-record manifest** now yields **15 explicit candidate clues from 15 sources**, up from seven; **eight are driving clues**. The helper retains separately stated final walks for review rather than treating a drive-to-parking distance as an entrance coordinate. Neither extraction nor the CLI chooses coordinates or publishes results.

This is a measured increase in recognized candidates, not an exhaustive recall estimate. Other narrative forms, tables, images and vague place references still need review. A focused copy of 317 cached government pages/maps was retrieved for local review; no new broad crawl was run.

## Map-derived areas

Primary map: [NPS Cave Loop Road PDF](https://www.nps.gov/npgallery/GetAsset/91097165-8374-4f02-8db8-b2a9d0ded4b0), also linked through the park's [maps page](https://www.nps.gov/labe/planyourvisit/maps.htm).

The actual PDF was rendered and visually inspected. Its 599 x 711 pixel rendering at 144 dpi has a north arrow and two agreeing scale bars: 250 m spans about 101 pixels; 0.25 mile spans about 162 pixels. The adopted local scale is **2.48 m/pixel**, with north upward.

The visitor-center map symbol at pixel (419,133) uses [NPS public landmark record 33814](https://mapservices.nps.gov/arcgis/rest/services/NationalDatasets/NPS_Public_POIs_Geographic/FeatureServer/0/query?objectIds=33814&outFields=POINAME%2CUNITCODE%2CXYACCURACY%2CPUBLICDISPLAY&outSR=4326&f=pjson). It is a public-display visitor-center record with **unknown XY accuracy**. The map's cave symbols, rather than their text labels, were manually read.

The result is an approximate local scale/landmark alignment, **not a fully controlled georeferencing fit**. A **250 m reviewer-chosen allowance** is retained around each read symbol. Sentinel's circle is **400 m**, enclosing both marked entrances plus that allowance. The allowance is a planning choice, not a measured error distribution.

Fifteen named areas: Mushpot, Indian Well, Labyrinth, Lava Brook, Thunderbolt, Golden Dome, Sentinel, Hopkins Chocolate, Blue Grotto, Juniper, Catacombs, Ovis, Paradise Alleys, Hercules Leg and Sunshine.

### Alignment check

No existing catalogue cave coordinates were used to fit the image. Afterwards, **18 separate public OSM/Wikidata positions** corresponding to the marked caves were compared with the read centers. All 18 lay inside the chosen circles; the maximum center difference was **167.1 m**. This checks agreement between public sources and the rough map reading. The sources are not independent surveyed field truth, so this does not establish entrance accuracy or confidence coverage.

## Route-based areas

Eight existing NPS place pages provide Lava Beds visitor-center drives: Valentine, Skull, Merrill, Heppe, Big Painted, Symbol Bridge, Balcony and Boulevard. Explicit final walking distances are added to drive distances when supplied. Symbol Bridge's place page says 0.5 mile walking while the [main caving table](https://www.nps.gov/labe/planyourvisit/caving.htm) says 0.7 mile; the larger figure is retained and the conflict is stated.

Quantified routes add a 100 m chosen landmark allowance. Valentine, Skull and Merrill do not quantify a final walk, so they use a **250 m chosen planning allowance**. All final radii round upward to 50 m. A route is not used as a probability model.

The first check found **7/8** separate public positions inside the original driving circles. Valentine's separate Wikidata position was 2,713.4 m from the landmark, **13.4 m outside** the initial 2,700 m area. The response was a uniform larger allowance for all three unquantified-walk cases, rather than a fitted offset for Valentine alone: Valentine 2,850 m; Skull 4,150 m; Merrill 4,800 m. The final **8/8 diagnostic** is informed by that check and is **not an independent validation result**.

Four additional, geographically distinct approaches:

| Area | Primary evidence | Radius |
| --- | --- | ---: |
| Coronado Cave | [NPS geodiversity guide](https://www.nps.gov/articles/nps-geodiversity-atlas-coronado-national-memorial-arizona.htm) places the cave 0.75 mile north of the visitor center; a [named NPS shuttle start](https://www.nps.gov/planyourvisit/event-details.htm?id=14CFEDAA-C8E3-B5F5-5925199473BDE0C0) supplies the landmark. | 1,350 m |
| Mainland sea-cave overlooks from Meyers Beach | [NPS Meyers Beach](https://www.nps.gov/places/meyers-beach.htm) gives a 2.5-mile shore-trail approach to the views; a [published NPS trailhead coordinate](https://www.nps.gov/apis/learn/news/apostle-islands-ice-caves-expected-to-open-if-conditions-remain-stable.htm) anchors it. This is not a statement that lake ice is safe or that every coastal cave lies inside. | 4,150 m |
| Snoqualmie east portal | [WTA's first-person trail guide](https://www.wta.org/go-hiking/hikes/iron-horse-tunnel) supplies the Hyak trailhead and one-third-mile approach. [Washington State Parks](https://parks.wa.gov/find-parks/state-parks/palouse-cascades-state-park-trail-central) supplies current seasonal rules. | 650 m |
| Ape Cave upper-exit approach | [USFS](https://www.fs.usda.gov/r06/giffordpinchot/recreation/ape-cave-interpretive-site) gives the interpretive-site landmark and 1.5-mile above-ground return from the upper exit to parking. | 2,550 m |

## Access and simple presentation

The [current NPS caving page](https://www.nps.gov/labe/planyourvisit/caving.htm), reviewed 2026-11-27, lists six relevant caves as closed: Sentinel, Juniper, Hercules Leg, Lava Brook, Labyrinth and Sunshine. These are tagged **Closed**. Other Lava Beds entries retain the explicit **Permit** requirement and a current-conditions link, without promising that entry is open on a future date.

Snoqualmie and Ape are tagged **Closed** for their published winter closures. Coronado and the Meyers Beach shore-overlook approach are tagged **Trail** using the operator descriptions. Lake/ice access is separately conditional; historic event opening notices are used only for the named landmark, not as current permission.

Each app entry has a short method and links to its original evidence. Pixel coordinates, scale calculations and diagnostic detail stay in the review files, not the ordinary visitor form.

## Files and reproducibility

- `scripts/terra_source_circle_candidates.py`: candidate extraction, explicit reviewed route calculation and reviewed local-scale map conversion. It does not fetch or publish.
- Core `distance_clues.py`: generalized surface-drive recognition. Existing walking behavior is retained.
- Tests: **53/53 passed** across the source-circle helper and original distance-clue suite, including unfamiliar route names and invalid/nonfinite inputs.
- Scratch `work/terra-circle-class-20261127/reviewed-circle-batch.json`: final 27 app-ready payloads. SHA-256 **f20480f2282eee7ac4c4b7bbd35c606a53e9c7e073b334087b706abb549d5752**.
- `labe-map-reading-audit.json`: landmark, image dimensions, scales, north orientation, all manually read marker positions and 18 comparisons.
- `labe-route-checks.json`: the original inconsistency, general allowance revision and eight final diagnostic comparisons.
- `expanded-clues.jsonl`: all 15 extractor candidates with original source IDs and locators.

Source cache, maps, candidate payloads and comparison files remain outside the Git commit. No private cave/ranch information, field confirmations, rope advice, paid services or new public accounts were introduced by this task.
