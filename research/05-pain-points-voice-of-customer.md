# 05 — Pain Points and Voice of the Customer: Cave Survey, Cave LiDAR, and the Scan-to-Map Gap

> **Correction (2026-09-18):** The DIVER figure (450 h + 200 h for a 5 km map) is the author's illustrative estimate; the author states she has not drawn a cave map herself. Treat as a scale indicator, not a measured baseline.


*Research memo for a startup converting raw cave LiDAR point clouds into survey maps (centrelines, outlines, cross-sections, editable maps). Compiled 2026-09-18.*

## How to read this document

- **Quotes are verbatim** unless marked *(paraphrase)*. Speakers are identified by role and source, not by name (forum usernames and author names are deliberately omitted; the URL lets you find them).
- Quotes were pulled from fetched pages via an automated extraction step. Wording was preserved as reported, but minor transcription differences (punctuation, elided words shown as "...") are possible. Before quoting externally, verify against the URL.
- **Evidence count** = number of distinct sources (threads, papers, articles) in which the pain appears, out of ~50 sources reviewed. It is a rough frequency signal, not a survey statistic.
- **Coverage gaps (important):** Cavechat/forums.caves.org was offline during research (connection refused; archive.org also blocked), Reddit could not be fetched, YouTube comments were not accessible, and the search quota was exhausted before Compass & Tape, Survex-list, and NSS Convention abstract searches could be completed. US grotto-newsletter voices are therefore under-represented; UK (ukcaving.com) and international (Therion list, peer-reviewed) voices dominate. Treat rankings as provisional for the US market.

---

## Top-10 pain points (ranked by how often they appear)

| # | Pain | Who feels it | Evidence count | Best short quote | URL |
|---|------|--------------|----------------|------------------|-----|
| 1 | **No credible workflow to turn a point cloud into a traditional 2D cave map** (plan outline, extended profile, symbols). Scans become models, not maps. | Volunteer cartographers; Therion/Survex users; archaeologists | 13 | "Is there currently a sensible workflow for deriving a 2D paper survey from a 3D model? ... I've not seen it ever actually done!" (UK caver, Dec 2024) | https://ukcaving.com/board/index.php?threads/handheld-3d-scanning-move-over-disto.32678/ |
| 2 | **SLAM/phone drift over long or featureless passages**; local accuracy fine, global shape wrong; fails survey grades. | Anyone scanning >100 m without loops; expedition surveyors | 11 | "I get a drift of between 1m and 2m per km without any other corrections or loops." (UK caver with commercial SLAM unit, 2022) | https://ukcaving.com/board/index.php?threads/lidar-cave-scanning.29057/page-2 |
| 3 | **Registering scans to an existing centreline/survey and aligning multiple scans is manual and slow**; scan has no centreline, so it is "incompatible" with cave-survey software. | Therion/Survex users; project cartographers; academic teams | 10 | "...try to manually match the LIDAR point cloud to the DistoX2 splay model ... it is very time consuming" (UK surveyor, Therion list, 2023) | https://mailman.speleo.sk/pipermail/therion/2023-November/009448.html |
| 4 | **Drafting takes as long as, or longer than, the underground work; maps lag data by years** (the drafting backlog). | Cartographers; project leaders; land managers waiting for maps | 10 | "An estimate of the time required to create a three mile (5km) map would be around 450 hours survey and cartography, and at least 200 hours of digitalization." (cave-diving cartographer) | https://divermag.com/creating-cave-maps/ |
| 5 | **Data volume and processing burden** (billions of points, terabytes, hours/days on a workstation, software chokes). | Everyone downstream of the scanner; NPS/university teams; hobbyists on laptops | 9 | "1030 individual scan setups, 1.9 terabyte of raw scanning data, 3.37 terabytes of process data, 74 billion actual points" (NPS scanning project presenter) | https://www.nps.gov/articles/000/laser-scanning-in-carlsbad-caverns.htm |
| 6 | **Hardware and software cost** puts scanning and especially the *good* processing software out of reach of volunteer cavers. | Grottos/clubs; volunteer surveyors; small operators | 9 | "the best results have come from very expensive LiDAR instrument manufactures software and other 3rd party paid for software. Bit out of my budget I'm afraid." (UK show-cave surveyor, Therion list, 2019) | https://www.mail-archive.com/therion@speleo.sk/msg07557.html |
| 7 | **A scan is not a map: it lacks interpretation and symbology** (pitches, boulders, drafts, water, ceiling steps are not labelled; the cartographer's judgement is still needed). | Traditional cartographers; map users (rescue, science) | 9 | "There is nothing to tell you if something is a pitch, a climb, a floor step, or a dangerous pile of loose boulders." (Therion contributor, 2023) | https://www.mail-archive.com/therion@speleo.sk/msg09159.html |
| 8 | **Cleaning: people, gear, water, moisture, railings, "ghost" points** must be removed, often manually, scan by scan. | Processing teams; archaeologists; NPS | 8 | "It is difficult to precisely remove people's legs and feet from the ground classification, as they are in direct contact with the ground." (archaeological survey team, ISPRS 2023) | https://isprs-annals.copernicus.org/articles/X-M-1-2023/179/2023/isprs-annals-X-M-1-2023-179-2023.pdf |
| 9 | **Range/coverage limits and fragile hardware in a hostile environment** (phone range 5-10 m "invents" walls; scanners bulky, fragile; tight squeezes). | Phone-LiDAR users; big-chamber surveyors; expedition cavers | 8 | "the iPhone has a 10 metre range. With passages larger than that, it just invents a ceiling or wall, even though there isn't one" (Therion contributor, 2023) | https://www.mail-archive.com/therion@speleo.sk/msg09160.html |
| 10 | **Fragmented toolchain and steep learning curve** (CloudCompare + MeshLab + Blender + Therion + Inkscape + QGIS; "none of us has prior experience with 3D models"). | Club cartographers; new adopters | 8 | "We have not experimented with creating maps in Therion from iphone generated 3d models. None of us has prior experience with working with 3d models" (Icelandic lava-tube surveyor, 2023) | https://www.mail-archive.com/therion@speleo.sk/msg09168.html |

**Runner-up (#11): Data sharing and location secrecy.** 5 sources. Scans are rarely published; managers restrict survey data; open-mapping of caves is opposed. See Section 5.

---

## 1. Drafting time vs. time underground: the drafting backlog

**What surveyors say (with numbers):**

- Cave-diving cartographer (DIVER magazine): "An estimate of the time required to create a three mile (5km) map would be around 450 hours survey and cartography, and at least 200 hours of digitalization." Also: "Cartographers often spend an equal amount of time digitalizing as they do on diving and dive logistics." And: "One of the most time-consuming aspects of cave cartography is drawing of the final map, or digitization of the sketch." — https://divermag.com/creating-cave-maps/
- Cave-diving survey instructor (Survey Down, intro): for a 10 km cave map, "approximately 120 hours" survey and exploration, "120 hours sketching underwater," and "180 hours on the computer managing survey data and digitizing the map"; "a typical cave map will take 8-12 weeks to complete if treated as a full-time job, with over 6 weeks of work being spent underwater." — https://www.surveydown.com/mapping-caves-introduction
- Same author on digitizing: it is "simple, but can be surprisingly time-consuming ... often taking longer than the dives themselves!" and "A cartographer can easily spend more hours than they would ever admit to, moving everything around on the map." — https://www.surveydown.com/mapping-caves-digitizing-the-map
- US grotto mapping page: "As much time will be taken to draft a final map in the comfort of your home or office as it took to survey the cave itself." — https://www.spgcavers.org/mapping-caves/
- Cavewhere author (software paper): "For large cave systems, hundreds of hours of drafting can be required by multiple people to complete a map." — https://cavewhere.com/wp-content/uploads/2020/03/Quick-3D-Cave-Maps-using-Cavewhere.pdf ; the product page leads with the question "Is your cartographer too slow?" and the claim that "Cartographers have to manually warp each survey shot in the sketch when drawing a 2D cave map." — https://cavewhere.com/
- Robotics researchers describing the Jenolan (Australia) traditional survey: "an extraordinary amount of surveying and data processing effort was invested in the multi-year project, which was carried out between 1987 and 2005." — https://legacy.caves.org/pub/journal/PDF/v76/cave-76-03-191.pdf
- Archaeological team (Belize): the scan collected in "less than a week of field work" what "previously took 3 field seasons with traditional cartography methods." — https://isprs-annals.copernicus.org/articles/X-M-1-2023/179/2023/isprs-annals-X-M-1-2023-179-2023.pdf
- Butler Cave (Virginia) survey project background *(from a search snippet only; page could not be fetched — treat as unverified)*: roughly 20 years of survey data had not been added to the map, and the lack of an updated map hindered exploration. — http://www.butlercave.org/butlercavesurvey/butlersurveybackground.html
- Land manager (Jewel Cave NM management plan, 2007): "Approval of exploration trips would be subject to available time and personnel needed to prepare maps, and survey and/or camp gear." and the plan lists as a constraint the need to "keep all records and documentation current, particularly cave maps and related data." — https://parkplanning.nps.gov/showFile.cfm?sfid=42842&projectID=17856

**Related pain — paper-to-digital conversion of legacy surveys:** UK cavers describe automatic tracing of old scanned surveys as inadequate ("The tracing was not good enough by any means, walls went round rocks and across pitch lines, even when guided") and describe "battling through Qgis to try to make sense of layering old surveys on maps and new surveys." — https://ukcaving.com/board/index.php?threads/paper-survey-to-digital-tool.32469/ . Another UK caver: "I once spent a lot of winter evenings recreating lost survey data from drawn up printed surveys." — https://ukcaving.com/board/index.php?threads/qgis-plugin.32283/

**Takeaway:** the community's own rule of thumb is roughly **1:1 to 1.5:1 drafting hours per underground hour**, and the digitizing step alone is routinely described as the longest single task. Confidence: high (five independent sources with numbers).

---

## 2. What happens to cave LiDAR scans today

Pattern across sources: scans overwhelmingly end up as **3D models, fly-throughs, virtual tours, volume/engineering measurements, or scientific datasets** — and only occasionally as a published cave map, and then via a manual tracing step.

- Therion contributor on a well-known UK phone-LiDAR project: "The stuff at 3DCaveSurveys is way cool - but it is not a cave map despite claims to the contrary" and "He calls it a 'model, not a map, and I agree with that nomenclature'". Also: "So far the 3D presentations I have seen of caves would be useful auxiliary material for a cave map, but they are no substitute for traditional maps." — https://www.mail-archive.com/therion@speleo.sk/msg09160.html
- Same contributor: "Point clouds are great for showing fancy fly-throughs for non-cavers...but they add a lot of confusion for a cartographer." — https://www.mail-archive.com/therion@speleo.sk/msg09159.html
- Therion developer describing current practice *(paraphrase)*: users extract an overhead view and cross-sections/profiles as JPG images and use them as drawing backgrounds for a traditional map; scans "can't completely replace the sketches or notes, as there is much information that can't be captured in the scans (air droughts, lake bottom etc.)". — https://www.mail-archive.com/therion@speleo.sk/msg09162.html
- UK show-cave surveyor (2019): "Firstly we put created an outline of the cave passage using point cloud software and exported as dxf ... I turned the dxf into a background sketch and drew around it and could output a nice pdf of our cave." — https://www.mail-archive.com/therion@speleo.sk/msg07551.html
- Icelandic lava-tube surveyor (2023): "I have experimented with using [an open-source] cave-outliner to generate outlines and cross-sections and used Inkscape to add details" and "we try to keep our scans to no more than 20 minutes at a time when surveying in difficult sections and stitch them together afterwards." — https://www.mail-archive.com/therion@speleo.sk/msg09168.html
- Finnish caver/developer (phone LiDAR blog): "I can also feed the 3D model to my 'Cave Outliner' software that draws a plan view map and cross sections based on the model" but "Lots to improve in various pieces of software, and scanning an entire complex form is very hard." — https://lidarnews.com/3d-models-of-caves-with-pocket-lidar/
- UK caver (2022) on why they scan: "It's just a great reference to have instead of esoteric drawings/sketches, and easily exported to software for quick 3D surveys." — https://ukcaving.com/board/index.php?threads/lidar-cave-scanning.29057/
- UK caver with a commercial SLAM scanner (2022): "LiDAR has not replaced our Distos and pocketPCs—yet." — https://ukcaving.com/board/index.php?threads/lidar-cave-scanning.29057/page-2
- NPS (Lehman Caves): scan became a virtual tour; the staff member "worked on developing the pointcloud and cleaning up the data, a time-intensive endeavor." No management map is mentioned. — https://home.nps.gov/articles/000/new-virtual-tour-of-lehman-caves.htm
- NPS (Carlsbad Caverns): "these data can be used to create the most accurate 2D and 3D maps of the cave to date" — note the future tense. — https://www.nps.gov/articles/000/laser-scanning-in-carlsbad-caverns.htm
- Show-cave operator (Capricorn Caves, Australia): data used so engineers "can choose two points in the virtual 3D cave image to determine the distance between them"; a bridge "was designed with the help of data collected in the first phase"; "the point cloud consists of 18 billion individual captured points (a lot of data!)." — https://capricorncaves.com.au/blogs/exploring-the-depths-capricorn-caves-3d-mapping-odyssey-using-lidar-technology/
- University team (Robber's Cave, Nebraska): "3.1 billion" points from "roughly 30 hours" of scanning; the rendering will help "make the case for adding Robber's Cave to the National Register of Historic Places." — http://news.unl.edu/article/laser-scanning-leads-to-3d-rendering-of-robber-s-cave
- Conservancy (Kentucky Karst Conservancy): goal to "digitally archive the cave" with plans for "3D printing portions of the digital cave model." — https://kentuckykarstconservancy.org/lidar/
- Academic dataset paper: LiDAR has been applied widely to caves, yet "most of these datasets are not widely available to the scientific community." — https://essd.copernicus.org/articles/17/4671/2025/
- Wikipedia (Oregon Caves FARO scan): "The data is not yet available for public use." — https://en.wikipedia.org/wiki/Cave_survey
- Grand Canyon research team (Scientific Reports 2025): SLAM scans of 10.2 km were used for structural geology/aquifer characterisation; the traditional map served as the check ("98% spatial agreement and overlap with the traditional survey-based map when superimposed in plan view"). — https://www.nature.com/articles/s41598-025-17472-6

**Why scans don't become maps (in their words):** no centreline; no symbology/interpretation; software cannot ingest the data; manual tracing is the only path and it is slow. Section 3 documents each.

---

## 3. Specific complaints about LiDAR in caves

### 3a. Drift and accuracy
- UK caver testing iPhone LiDAR (2020): "significant error after 25m, significant survey drift (consistently >5%)" and "trying to turn it into useable 2d map remained a massive challenge." — https://ukcaving.com/board/index.php?threads/iphone-12-pro-is-going-to-be-a-revolution-in-cave-surveying.27168/page-2
- UK caver (2022): "From memory the drift was equivalent to almost 3% a station which would make it massively fall short of a BCRA grade 5 survey." — https://ukcaving.com/board/index.php?threads/lidar-cave-scanning.29057/
- UK caver with commercial SLAM unit (2022): "I get a drift of between 1m and 2m per km without any other corrections or loops." Another: SLAM "is still susceptible to drift" and uniform passages "by far the worst." — https://ukcaving.com/board/index.php?threads/lidar-cave-scanning.29057/page-2
- Robotics researchers (Zebedee, Jenolan): "The observed RMS errors grow linearly with distance, at a rate of 2 to 5 percent of distance traveled" (handle trajectory; ~0.67% for the scanner itself); "accumulating yaw drift along a 500 m branch ... has introduced a large error"; "without an opportunity to close the traverse, there are no constraints to correct the error." — https://legacy.caves.org/pub/journal/PDF/v76/cave-76-03-191.pdf
- Grand Canyon team (GeoSLAM ZEB Horizon): "At 500 m from the entrance the RMSE was 0.5 m of drift, increasing to 0.87 m at 1.07 km." — https://www.nature.com/articles/s41598-025-17472-6
- NASA KNaCK team: the LiDAR map "is shown to be accurate at the local scale but shows considerable drift from the traditional survey at the global scale"; "frequent jostling of the instrument due to rugged and confined terrain interferes with dead reckoning." — https://ntrs.nasa.gov/api/citations/20240000773/downloads/ARA%20Winter%20Tech%20Abstract%20WEK%20et%20al.pdf
- Icelandic lava-tube surveyor (iPhone): "magnetic anomalies do still sometimes cause us some issues, the models tend to tear and become inaccurate" and "In tight passages it is also very easy to bump the phone against the floor or ceiling and due to the accelerometers this always messes up the map." — https://www.mail-archive.com/therion@speleo.sk/msg09168.html
- US caver opening the Therion thread: "How does the iPhone know where it is? There is no GPS in a cave ... Inertial navigation also has big problems dealing with a cave environment." — https://www.mail-archive.com/therion@speleo.sk/msg09154.html
- Croatian/Polish research team (Mandeye): "One limitation of dynamic real-time scanning is the accumulation of errors during a prolonged scanning period"; a georeferencing error "caus[es] the entire remaining ground plan to rotate by the magnitude of the error." — https://digitalcommons.usf.edu/ijs/vol53/iss3/7/
- Vendor guidance (Emesent): "Smaller scans are often more accurate than larger ones as they will accumulate less drift" and "the data can become distorted if the environment lacks distinct features." — https://knowledge.emesent.com/a-guide-to-scanning-in-challenging-environments

### 3b. Registering to existing survey / aligning multiple scans / no centreline
- Therion contributor: "at the moment, it has no centreline ... so that currently makes it quite incompatible with Therion"; "a centreline does not exist." — https://www.mail-archive.com/therion@speleo.sk/msg09160.html
- UK surveyor: "You need to have something sufficiently large enough on your DistoX2 survey stations to register within your point cloud" and manual matching "is very time consuming." — https://mailman.speleo.sk/pipermail/therion/2023-November/009448.html
- Same surveyor (2019): "I found Survex gets a bit overwhelmed with millions of LiDAR data"; "I then manually matched the Survex output of the above LiDAR data to some known DistoX2 observations...Several iterations are needed with these." — https://www.mail-archive.com/therion@speleo.sk/msg07552.html
- French caver (Therion list): "The best would definitely be to have a code computing virtual survey stations to input it in therion." — https://www.mail-archive.com/therion@speleo.sk/msg09163.html
- Archaeological team (Belize): "Our initial attempt was manually aligning pairs of scans in CloudCompare, and attempting to refine the alignment using Emesent Processor's merge functionality, as well as CloudCompare's iterative closest point algorithm, but both failed to converge." They resorted to manually aligning "each pair of point clouds in 6 degrees of freedom" in a commercial package. — https://isprs-annals.copernicus.org/articles/X-M-1-2023/179/2023/isprs-annals-X-M-1-2023-179-2023.pdf
- Grand Canyon team: registration was done by "manually registering scans together using FARO SCENE." — https://www.nature.com/articles/s41598-025-17472-6
- UK caver (2020): "This is why the Caveatron looks like the 'right' idea to me...uses a 'conventional' laser/compass survey to hang the LIDAR on." — https://ukcaving.com/board/index.php?threads/iphone-12-pro-is-going-to-be-a-revolution-in-cave-surveying.27168/page-2
- Robotics researchers: for merging datasets "some repeated coverage is required between the scanned areas" and they "elected to incorporate the station coordinates into our solution for added reliability and georeferencing." — https://legacy.caves.org/pub/journal/PDF/v76/cave-76-03-191.pdf

### 3c. File size and processing time
- NPS Carlsbad: "1030 individual scan setups, 1.9 terabyte of raw scanning data, 3.37 terabytes of process data, 74 billion actual points"; filtering railing reflections "we still had to do that on each of the 1000 plus scans." — https://www.nps.gov/articles/000/laser-scanning-in-carlsbad-caverns.htm
- Archaeological team: "managing the 3D point cloud of billions of points is problematic, and needs to be decimated or transformed into another format for analysis"; 4 field days yielded "4.1 billion points"; classification was "a highly manual and iterative process." — https://isprs-annals.copernicus.org/articles/X-M-1-2023/179/2023/isprs-annals-X-M-1-2023-179-2023.pdf
- Therion contributor on importing scans as splays: "That is more data than I would ever want to work with in Therion ... the entire thing would be a mass of splay lines, and would just be a grey blob"; "I still wouldn't want to be using Therion to draw up LiDAR data, just because there is so much that it becomes unusable." — https://www.mail-archive.com/therion@speleo.sk/msg09160.html and msg09159.html
- UK caver (2020, iPhone): "it's a slow process and the processing time can become quite significant." — https://ukcaving.com/board/index.php?threads/iphone-12-pro-is-going-to-be-a-revolution-in-cave-surveying.27168/page-2
- UK caver (2022): "Does anyone know if it still takes hours - or is that on a personal PC sans Amazon account?" — answered by another: "it took a whole 15 mins to walk and slowly scan, and about 15 mins of processing and that's on my laptop!" — https://ukcaving.com/board/index.php?threads/lidar-cave-scanning.29057/
- Counter-evidence: SLAM vendors and the CSIRO team report processing "less than the time spent collecting the data" (Zlot/Bosse) and "less than 30 minutes" for two missions (GeoSLAM review, https://www.heliguy.com/blogs/posts/geoslam-lidar-scanner-review/ ). The processing pain is therefore concentrated **after** trajectory solving — in cleaning, classification, registration and drafting — not in SLAM itself.

### 3d. Cleaning people, gear, water, noise
- Archaeological team: "As SLAM-based lidar continuously acquires point data from all around, it is difficult to avoid being caught in the scans, and any movement will result in additional 'ghost' points." — ISPRS 2023 (URL above)
- Dataset authors: removed "erroneous pulse returns due to excess moisture, water droplets, or interference with airborne particles" plus operator occlusions using a CloudCompare plugin; "it is impossible to anticipate precisely the density of the final assembled point cloud." — https://essd.copernicus.org/articles/17/4671/2025/
- Therion contributor: "no LiDAR scanner copes well with water." — msg09160 (URL above)
- UK caver/developer listing phone-LiDAR failure modes (2024): "Lighting...Lighting(2)...Range...Hard maths...Missed bits/disconnections...Scrotty bits...Water." — https://ukcaving.com/board/index.php?threads/handheld-3d-scanning-move-over-disto.32678/
- NPS: "organic surfaces a much more difficult to represent accurately" than geometric structures (soda straws etc.). — Carlsbad URL above

### 3e. Lack of symbology / cannot produce a "real" map
- Therion contributor: "There is nothing to tell you if something is a pitch, a climb, a floor step, or a dangerous pile of loose boulders." — msg09159
- Therion developer: scans "can't completely replace the sketches or notes, as there is much information that can't be captured in the scans (air droughts, lake bottom etc.)". — msg09162
- UK caver (2020): "what exactly is the passage outline when viewed from above, as all you can see are the maximum extents at all levels." — https://ukcaving.com/board/index.php?threads/can-lidar-help-produce-cave-surveys.26513/
- UK caver (2022): "It falls down when we want to produce a 2D map, it can be done but ... it's a lot of faff...the passage detail will not be clear." — https://ukcaving.com/board/index.php?threads/lidar-cave-scanning.29057/
- UK caver with commercial scanner (2022): "The LiDAR captures everything" but "the skill of the caving cartographer remains—interpreting" the data "to create a map." — page-2 URL above
- Archaeological team: "small ceramic fragments <10cm which litter the floors ... are not visible at all in the scan data, despite being clearly visible when walking through the cave"; the basemap "does not represent ceiling heights, so identifying which areas a human could walk through would require additional information." — ISPRS 2023
- Therion list (2019), a Czech Therion user asked the question directly: "I'm curios if there is a software able to create vector map outline from cloud data automatically." A UK surveyor replied: "Natural surfaces such as caves are more difficult for Point Cloud software to deal with automatically." — https://www.mail-archive.com/therion@speleo.sk/msg07556.html
- UK caver (2024): converting 3D scans to 2D surveys would require "a skilled professional software developer...to spend the next 10 years developing a 3D-2D interpreter." — handheld-3d-scanning thread URL above

### 3f. Software cost and learning curve
- UK show-cave surveyor: "the best results have come from very expensive LiDAR instrument manufactures software ... Bit out of my budget I'm afraid" and "To a great extent this may be me not knowing how to use the open source software correctly." — msg07557
- UK surveyor on free tools: "MeshLab - lots of functionality, poor interface." — msg07556
- Finnish caver/developer: "There's some difficulties, however, such as the Blender tools having been primarily made for objects and now we're dealing with spaces." — iPhone thread page-2
- UK caver (2020): "The medium term future of cave surveying is still producing a user friendly version of Therion." — same
- Hydrogeologist/NCKRI director (Eos): "a good lidar scanner can cost over a hundred thousand dollars"; cave explorer: "they'll sell the $150,000 scanner because they will have no more use for it." — https://eos.org/articles/laser-beams-brighten-prospects-for-cave-science
- NPS: the scanner cost "$123,000, not including the cost of software and maintenance." — Carlsbad URL
- Research team: "One of the main reasons why mobile mapping has not gained broader adoption in cave surveying is the high cost of such systems" and "Speleology is usually a non-profit activity, relying on the efforts of voluntary cavers." Their DIY unit "can be assembled for less than 1,000 EUR." — https://digitalcommons.usf.edu/ijs/vol53/iss3/7/
- UK caver (2020): "Historically Lidar kit has been stupidly expensive and has not really been within the realms of your average cavers budget." — can-lidar-help thread
- The Belize workflow needed four separate packages (Emesent Processor, CloudCompare, Leica Register360, Agisoft Metashape) plus GIS. *(paraphrase of the methods section, ISPRS 2023)*

### 3g. Range and fragility
- Therion contributor: "the iPhone has a 10 metre range. With passages larger than that, it just invents a ceiling or wall, even though there isn't one." — msg09160
- UK caver (2020) on iPhone: "With a maximum range of 5 metres, it'll take a bit of time and some aerial acrobatics to cover Titan." — iPhone thread page 1
- Robotics researchers: terrestrial LiDAR "has seen relatively limited use in caves, most likely due to the high cost of the scanners, as well as the size, weight, and fragility of the equipment." — JCKS 2014
- Hydrogeologist (Eos): "we're taking it into an environment that is hostile to electronics"; "The equipment isn't terribly portable." — Eos URL
- Caveatron designers: early LiDAR "bulky, extremely expensive and not suited to cave environments"; their own low-cost module had "a limited range of four meters." — http://www.caveatron.com/documents/Caveatron_Paper_Proceedings_ICS_2017.pdf

---

## 4. What makes a map trustworthy; what makes surveyors reject one

- **Grades and closure are the currency of trust.** BCRA: Grade 5 requires "Horizontal and vertical angles measured to ±1º; distances should be observed and recorded to the nearest centimetre"; Grade 6 needs station position error "less than ±2.5 cm"; surveyors must follow "the spirit of the definition and not just the letter." — https://bcra.org.uk/surveying/ . A UK caver dismissed a phone scan precisely because 3%/station drift "would make it massively fall short of a BCRA grade 5 survey." — lidar-cave-scanning thread.
- **Loop closure** is the operational test: "Any gap between the first and last stations is called a loop-closure error" and software can "close the loop" by distributing error. — https://en.wikipedia.org/wiki/Cave_survey . A SLAM-oriented parallel: "loop closures do not occur at discrete stations (as there are no stations), but rather are detected automatically and continuously." — JCKS 2014.
- **Error taxonomy used by trainers:** "Random," "Systematic," "Special Cause (Blunder)"; "some types are expected and acceptable; whereas other types can result in unacceptably inaccurate maps." — https://www.derekbristol.com/blunders
- **Completeness and legibility matter as much as geometry.** ASF standards convenor: "Sketch and note everything you intend putting on the final map"; a good map is "the combined use of Plan, Profile and Sections to produce a useful picture of the cave form in all three dimensions"; the title block must carry grade, credits, survey date, draftsman, scale, and declination. — https://hinko.org/hinko/Dowloads/11/2/XI-2-11.pdf . US grotto page: "neatness and legibility are crucial." — https://www.spgcavers.org/mapping-caves/
- **A line plot is not a map.** Cave-diving cartographer: "There is also a sentiment within the cave community that a survey of the cave lines is not really a map—if the lines are changed, the survey becomes inaccurate." — DIVER URL
- **Traditional maps are trusted but acknowledged to be subjective.** Caveatron designers: traditional techniques "are trusted and for the most part reliable," but "prone to error and estimates (especially in the sketches)." — ICS 2017 paper. Archaeological team: "The accuracy of these maps depends on the skills of the person making the sketch." Research team: LiDAR results "do not depend on the subjective interpretation of the cartographer, as is the case with traditional speleological drawings," while traditional surveys "frequently exhibit errors in the meter range due to cumulative deviations." — IJS 2025.
- **Scans are checked against the survey, not the other way round.** Grand Canyon: "98% spatial agreement and overlap with the traditional survey-based map"; KarstConduitCatalogue computed "the root mean square of residuals ... between the two sets of points" at DistoX-measured targets.
- **Accuracy on published open maps is policed publicly.** On an OpenStreetMap cave import: the mapper "has mixed up the original and Ogof Gam entrances: what this shows of their caving background is unclear." — https://ukcaving.com/board/index.php?threads/openstreetmapping-of-caves.31978/

**Takeaway:** a scan-derived map will be rejected if it (a) cannot state a grade/closure figure tied to survey stations, (b) omits the standard elements (plan + profile + sections, symbols, title block with grade and date), or (c) contains geometry that visibly disagrees with the DistoX centreline. Confidence: high on (a) and (c), medium on (b).

---

## 5. Attitudes: resistance, "scan vs. sketch," secrecy and sharing

**Skeptics (traditional cartographers):**
- "if it takes many many hours to generate 100m of 3D passage data alone then you might as well have just sketched it better." (UK caver, 2022) — lidar-cave-scanning thread
- "The main challenge is what to actually do with the data. Are there any current LiDAR produced surveys or images that are actually better than 'old tech'?" (UK caver, 2020) — iPhone thread
- "Buying a new iPhone to survey a cave seems a bit like buying a Ferrari to do the shopping with." (UK caver, 2020) — iPhone thread
- "I don't think LIDAR or iPhones will be replacing Disto's any time soon!" (UK caver, 2024) — handheld-3d-scanning thread
- "to produce a regular survey I think the disto/pda/phone combo is still the quickest and easiest method." (UK caver, 2020) — can-lidar-help thread
- Therion contributor: "It is already hard enough drawing up a survey that has a lot of regular splays because the team got over-enthusiastic with the Disto." — msg09159
- Show-cave guide site: "basic drawing board skills will never be replaced with technology as long as magnetic north influences the outcome." — https://www.stumpcrosscaverns.co.uk/how-cave-systems-are-mapped-out

**"Complement, not replacement" is the dominant moderate position:**
- "It is a good addition, rather than an alternative I think." (UK caver, 2020) — can-lidar-help thread
- "The LIDAR survey was also handy for spotting features in the roof, such as the 40 m high aven that I had missed." (UK caver, 2020) — same
- Research team: LiDAR "complements traditional speleological surveying using a polygonal traverse," each serving "as an independent control measurement for the other." — IJS 2025
- Grand Canyon team: "the survey team was faster when documenting more hazardous passages, including low crawls partially filled with water." — Sci. Reports 2025

**Enthusiasts and converts:**
- Icelandic lava-tube surveyor: "We have easily halved the survey time in addition to removing much of the frustrations of the previous methods using the disto x." — msg09168
- UK caver: "Perhaps we shouldn't be looking to make laser data conform to traditional survey standards but updating the normal standards." — can-lidar-help thread
- UK caver: "The price will be very reachable for most cavers as soon as it is in-phone." — lidar-cave-scanning page 2
- Robotics researchers: results "can be produced much more efficiently, within a day or two for Jenolan; automatically, as the required operator expertise is minimal." — JCKS 2014

**The 2D-vs-3D philosophical split:**
- Therion/Survex maintainer: "the right thing to do with a point cloud is use it to draw a 3D simplification rather than try to convert it to a traditional 2D simplification" — adding "Not everyone is convinced of this argument." — https://www.mail-archive.com/therion@speleo.sk/msg09161.html
- VR-survey developer: "it's a lot more fun to use, and simpler because you're not trying to represent something that is fundamentally 3D in a technical 2D diagram." — https://ukcaving.com/board/index.php?threads/virtual-reality-cave-surveying-tunnelvr.28300/
- Yet the same developer concedes the VR tool's paper export "is not as mature as Therion in that respect" *(reported by a Therion contributor, msg09160)*.

**Secrecy and data sharing (5 sources; evidence thinner than the technical pains):**
- Land manager (Jewel Cave NM plan): "At Jewel Cave, there is a need to limit the distribution of this data, including cave survey data and maps." — NPS planning PDF URL above
- On open-mapping caves: "the real world implications of this...is that these caves will get more footfall, potentially increase callouts etc. This is already an issue for MR teams" and "The detail shown is obviously based on copyright publications and no credits are provided." — openstreetmapping thread
- Dataset authors: "most of these datasets are not widely available to the scientific community." — ESSD 2025
- Oregon Caves scan: "The data is not yet available for public use." — Wikipedia cave survey
- Counter-current: a UK phone-LiDAR project advertises "open access 3D cave map data." — https://3dcavesurveys.com
- *Not found in this pass:* explicit fear that georeferenced point clouds leak entrance locations. This is likely discussed on Cavechat/Reddit (inaccessible). Confidence: low.

---

## 6. What land managers and agencies want, and their complaints

- **Maps as the foundation for everything else.** NCKRI director: "Without these maps, we can't do the science in any effective manner." State cartographer: "To be able to show people who will never go there why it's worth saving is what the lidar is for me." — Eos URL
- **Data standards and integrity.** Jewel Cave plan goal: "Collect and distribute cave survey and cartographic data in a manner that will insure accuracy, thoroughness, consistency, and integrity, and which will meet all research and management needs." Also: "There is currently no national standard for the collection of cave survey and cartographic data." And: "While surveying and mapping produces information on the shape and extent of cave passages, it does not provide detailed information on the features found within them." — NPS planning PDF
- **Scale and monitoring.** NPS geological monitoring guidance recommends "cave mapping with a minimum scale of 1:240 (1 inch equals 20 ft)" for impact assessment; LIDAR "Repeated scanning at intervals can be used to monitor even small changes," but "even at these resolutions, the types of visitor impacts that can be detected are limited to relatively large impacts," and "in a highly decorated cave, anything more than a very small area can take many hours to monitor." — https://www.nps.gov/articles/caves-and-karst-geological-monitoring.htm
- **Survey as a condition of exploration.** Timpanogos plan: "Any new discoveries of caves or cave passage will require survey during exploration" using "2006 Carlsbad Caverns National Park cave survey standards." — https://www.nps.gov/tica/learn/management/cave-management-plan.htm
- **Infrastructure/engineering deliverables.** Show-cave operator: data "will allow our engineers and builders to plan and construct replacement infrastructure like bridges and boardwalks." — Capricorn URL. NPS Carlsbad: "It's simple to take measurements of distance or angles" and "estimate slope, volume, etc."
- **Inventory-linked maps.** Jewel Cave interpretive page: inventory data "can be used to generate maps of the cave highlighting areas where water is found or where a certain unusual feature can be seen." — https://www.nps.gov/jeca/learn/nature/surveying.htm
- **Cross-boundary GIS.** "Over 45 percent of Jewel Cave's 140 miles of surveyed passages extend beneath adjacent Forest Service land." — NPS planning PDF *(implies a need for georeferenced polygons that agencies can share)*.
- **Complaint about turnaround:** explicit only indirectly — exploration approvals "subject to available time and personnel needed to prepare maps" (Jewel Cave). No agency source was found stating "our maps are out of date" in those words. Confidence: medium-low; agency voice is under-sampled here.

---

## 7. Explicit "I wish there were software that..." / "the missing piece is..." statements

| Statement | Speaker / source |
|---|---|
| "I'm curios if there is a software able to create vector map outline from cloud data automatically." | Czech Therion user, 2019 — https://www.mail-archive.com/therion@speleo.sk/msg07556.html |
| "Is there currently a sensible workflow for deriving a 2D paper survey from a 3D model?" | UK caver, 2024 — handheld-3d-scanning thread |
| "does this fail because we have no survey data, centreline etc and it is impossible to do this or am I missing something." | UK show-cave surveyor, 2019 — msg07551 |
| "The best would definitely be to have a code computing virtual survey stations to input it in therion, it could also be based on the trajectory of the camera." | French caver, 2023 — msg09163 |
| "The medium term future of cave surveying is still producing a user friendly version of Therion." | UK caver, 2020 — iPhone thread page 2 |
| "I'm currently mostly focused on trying to make decent cross sections and simplified maps out of the 3D models." | Finnish caver/developer, 2021 — iPhone thread page 2 |
| Therion roadmap *(paraphrase)*: scan "a 3D scrap" with visually marked stations, assign station names, let Therion "warp the 3D scrap and align it with the centreline" and "smoothly join adjacent 3D scraps." Tracked as an open GitHub issue since Dec 2022 with no assignee. | Therion developer — msg09162 ; https://github.com/therion/therion/issues/475 |
| "can it cut the mustard when it come to producing a traditional survey?" | UK caver, 2020 — can-lidar-help thread |
| "processing the large point clouds from these scanners to produce detailed, yet manageable 'maps' remains a challenge." | Archaeological team, 2023 — ISPRS URL |
| Whole paper framed as "how to convert 3D clouds into traditional cave ground plans and extended profiles ... ready to be submitted to cave cadasters." | Research team, IJS 2025 |
| "Lots to improve in various pieces of software, and scanning an entire complex form is very hard." | Finnish caver/developer — lidarnews URL |

---

## 8. Published time and cost figures for processing a cave scan into a deliverable

| Project | Capture | Processing / effort | Output | Source |
|---|---|---|---|---|
| Las Cuevas, Belize (Hovermap SLAM) | 335 m in 4 days (38 scans over 2 days + 2 days testing); 4.1 B points | Manual pairwise alignment in Register360; manual floor classification in Metashape ("highly manual and iterative"); no hour count given | 4.5 mm GSD raster basemap for GIS tracing | ISPRS 2023 |
| Carlsbad Caverns (Leica P40, $123k) | 1,030 setups; 1.9 TB raw | 3.37 TB processed; intensity filtering repeated on "each of the 1000 plus scans" | 3D documentation; 2D/3D maps "can be" produced | NPS article |
| Grand Canyon caves (ZEB Horizon) | 10.2 km in 25 days (45 days total fieldwork per press release); packs up to 55 lb | Manual registration in FARO SCENE; RMSE <10 mm between scans; 0.87 m drift at 1.07 km | 750 M-polygon model; structural analysis | Sci. Reports 2025; ScienceDaily |
| Jenolan (Zebedee) | 15.5 h of scanning over 4 visits, 17.1 km traverse; 2.7 B points | Processing "less than the time spent collecting the data" | 3D model; compared to 1987-2005 traditional survey | JCKS 2014 |
| Robber's Cave, Nebraska | "roughly 30 hours" scanning; 3.1 B points | Not stated | Historic-register rendering | UNL news |
| Capricorn Caves (tripod TLS) | ~6 min per scan; 18 B points | Points "significantly reduced" to a low-res mesh for area/volume | Engineering measurements; bridge design | Capricorn blog |
| Croatian caves (Mandeye DIY, <1,000 EUR; also FARO X330 + BLK360) | 3-5 people, 12 full days, ~14 h/day (static + dynamic) | Multi-step open-source pipeline (HDMapping + CloudCompare); no hours given | Ground plan + extended profile + sections | IJS 2025 |
| UK phone LiDAR (hobbyist) | 15 min walk-scan | 15 min on a laptop | 3D model only | ukcaving 2022 |
| Iceland lava tubes (iPhone) | Scans capped at 20 min segments; "50-metres dig scanned ... in around 30 minutes" | Stitching + cave-outliner + Inkscape; "halved the survey time" overall | Outline + sections, hand-finished | Therion list 2023 |
| Traditional baseline (diving) | 120 h survey + 120 h sketch per 10 km | 180 h digitizing | Finished map | Survey Down |
| Traditional baseline (diving) | 450 h survey + cartography per 5 km | 200 h digitizing | Finished map | DIVER |

*Notable absence:* no source gives an hourly figure for the scan-to-finished-map step specifically. The nearest are the traditional digitizing figures (180-200 h per 5-10 km) and the qualitative "highly manual and iterative" / "very time consuming" statements. This is itself a finding: nobody has yet measured the step your product targets.

---

## What this means for the product

1. **The market's stated problem is exactly your product's job — and it is currently unsolved in the users' own words.** The highest-frequency pain (13 sources, 2019-2024) is "no sensible workflow from point cloud to 2D survey." The Therion project has had this as an open issue since 2022; a paper was published in 2025 just to explain a manual CloudCompare recipe. A UK caver estimated it would take a professional developer "the next 10 years." Positioning: be the answer to the question the Czech Therion user asked in 2019.

2. **Trust is earned through the centreline, not the point cloud.** Every accepted use of scan data hangs it on DistoX/survey stations (Caveatron "station card," KarstConduit targets, Kevin Dixon's manual matching, Grand Canyon's 98%-overlap check). The product must (a) ingest an existing centreline (Survex .3d / Therion / Compass / Walls) and register the cloud to it, (b) output an *equivalent centreline with stations* when none exists ("virtual survey stations"), and (c) report closure/residual figures in BCRA/UIS grade language. Without this, traditional cartographers will call the output "a model, not a map."

3. **Drift handling is a feature, not a caveat.** Users quote 1-2 m/km, 3%/station, >5% at 25 m, 0.87 m at 1 km. Offer: loop-closure to survey stations, per-segment warping (the Therion "3D scrap" idea), and an honest drift report. Emesent's own advice ("smaller scans ... less drift") means users will arrive with many short segments to stitch — make multi-scan alignment first-class.

4. **Symbology and interpretation must stay human-in-the-loop, but pre-populated.** The strongest objection is "nothing to tell you if something is a pitch, a climb, a floor step." Auto-derive what geometry can give (walls, floor/ceiling, cross-sections, pitches by vertical drop, boulder fields by roughness, water by intensity/no-return) and expose it as editable Therion/Survex/Illustrator-compatible layers, with the sketcher's annotations (air draughts, lake bottoms, ceramics <10 cm) as explicit "field notes" inputs. Deliver plan + extended profile + sections + title block (grade, date, credits) or the output will not pass the cartographer's checklist.

5. **Cleaning is a hidden time sink you can own.** Ghost points from operators, legs on the floor, water droplets, railings — currently removed "on each of the 1000 plus scans." Automated operator/gear removal and moisture-noise filtering is a concrete, demonstrable win.

6. **Price for volunteers, sell to institutions.** The recurring refrain is "out of my budget," "self-funded," "non-profit activity." Free/cheap for grottos (builds trust and the library of validated maps); paid for NPS/USFS/state surveys, show caves, and archaeology teams, who already spend on Register360, FARO SCENE and Metashape licences and count effort in field seasons. The land-manager pitch is not "pretty 3D" but *current* maps at 1:240, GIS polygons that cross agency boundaries, inventory-linked layers, and repeat-scan change detection.

7. **Reduce the toolchain, not just the step.** Users today chain 4-6 packages (Emesent/GeoSLAM Connect, CloudCompare, MeshLab, Blender, Register360, Metashape, Therion, Inkscape, QGIS). A single import-to-editable-map path with exports to Therion (.th2), Survex, SVG/Illustrator, DXF and GIS (SHP/GeoPackage) addresses the "none of us has experience with 3D models" barrier directly.

8. **Attitude risk: the "complement, not replacement" camp is your ally; the "sketch it better" camp is your risk.** Do not market "replace sketching." Market "finish the map this month" — the drafting backlog (1:1 to 1.5:1 drafting-to-underground hours; 200 h per 5 km) is a pain even the skeptics share. Also expect a **2D-vs-3D ideological split** in the Therion/Survex core; supporting 3D editing (TunnelVR-style) as an alternative view, while shipping the 2D deliverable, avoids taking a side.

9. **Secrecy/sharing design:** offer local-first processing and stripped-coordinate exports. Land managers explicitly "limit the distribution" of survey data; cavers object to open cave mapping because of "footfall" and "callouts." Do not require cloud upload of georeferenced clouds.

10. **Measure what nobody has measured.** No public figure exists for hours-from-cloud-to-map. Instrument your pilots and publish "X hours of scanning → finished Grade-N map in Y hours" against the 180-200 h digitizing baselines. That single number would be the most quotable proof point in this market.

---

## Source list (all URLs referenced)

Forums / mailing lists
- https://mailman.speleo.sk/pipermail/therion/2023-November/009448.html
- https://www.mail-archive.com/therion@speleo.sk/msg09154.html (thread start), msg09155, msg09156, msg09157, msg09158, msg09159, msg09160, msg09161, msg09162, msg09163, msg09167, msg09168
- https://www.mail-archive.com/therion@speleo.sk/msg07551.html, msg07552, msg07553, msg07554, msg07555, msg07556, msg07557 (2019 thread)
- https://ukcaving.com/board/index.php?threads/lidar-cave-scanning.29057/ (and /page-2)
- https://ukcaving.com/board/index.php?threads/iphone-12-pro-is-going-to-be-a-revolution-in-cave-surveying.27168/ (and /page-2)
- https://ukcaving.com/board/index.php?threads/can-lidar-help-produce-cave-surveys.26513/
- https://ukcaving.com/board/index.php?threads/handheld-3d-scanning-move-over-disto.32678/
- https://ukcaving.com/board/index.php?threads/virtual-reality-cave-surveying-tunnelvr.28300/
- https://ukcaving.com/board/index.php?threads/paper-survey-to-digital-tool.32469/
- https://ukcaving.com/board/index.php?threads/qgis-plugin.32283/
- https://ukcaving.com/board/index.php?threads/openstreetmapping-of-caves.31978/
- https://github.com/therion/therion/issues/475

Peer-reviewed / conference
- https://digitalcommons.usf.edu/ijs/vol53/iss3/7/ (Mandeye; PDF at https://www.ippt.pan.pl/repository/open/o9343.pdf)
- https://isprs-annals.copernicus.org/articles/X-M-1-2023/179/2023/isprs-annals-X-M-1-2023-179-2023.pdf (Las Cuevas)
- https://legacy.caves.org/pub/journal/PDF/v76/cave-76-03-191.pdf (Zebedee / Jenolan)
- http://www.caveatron.com/documents/Caveatron_Paper_Proceedings_ICS_2017.pdf and https://www.caveatron.com/
- https://www.nature.com/articles/s41598-025-17472-6 (Grand Canyon)
- https://www.sciencedaily.com/releases/2026/06/260602021648.htm
- https://essd.copernicus.org/articles/17/4671/2025/ (KarstConduitCatalogue)
- https://ntrs.nasa.gov/api/citations/20240000773/downloads/ARA%20Winter%20Tech%20Abstract%20WEK%20et%20al.pdf (NASA KNaCK)
- https://cavewhere.com/wp-content/uploads/2020/03/Quick-3D-Cave-Maps-using-Cavewhere.pdf and https://cavewhere.com/

Agencies / managers
- https://parkplanning.nps.gov/showFile.cfm?sfid=42842&projectID=17856 (Jewel Cave Cave & Karst Management Plan EA, 2007)
- https://www.nps.gov/articles/caves-and-karst-geological-monitoring.htm
- https://www.nps.gov/tica/learn/management/cave-management-plan.htm
- https://www.nps.gov/articles/000/laser-scanning-in-carlsbad-caverns.htm
- https://home.nps.gov/articles/000/new-virtual-tour-of-lehman-caves.htm
- https://www.nps.gov/jeca/learn/nature/surveying.htm

Operators, conservancies, press, guides
- https://eos.org/articles/laser-beams-brighten-prospects-for-cave-science
- https://capricorncaves.com.au/blogs/exploring-the-depths-capricorn-caves-3d-mapping-odyssey-using-lidar-technology/
- https://kentuckykarstconservancy.org/lidar/
- http://news.unl.edu/article/laser-scanning-leads-to-3d-rendering-of-robber-s-cave
- https://lidarnews.com/3d-models-of-caves-with-pocket-lidar/
- https://3dcavesurveys.com
- https://divermag.com/creating-cave-maps/
- https://www.surveydown.com/mapping-caves-introduction and https://www.surveydown.com/mapping-caves-digitizing-the-map
- https://www.spgcavers.org/mapping-caves/
- https://www.stumpcrosscaverns.co.uk/how-cave-systems-are-mapped-out
- https://hinko.org/hinko/Dowloads/11/2/XI-2-11.pdf (ASF map guide)
- https://bcra.org.uk/surveying/
- https://www.derekbristol.com/blunders
- https://en.wikipedia.org/wiki/Cave_survey
- https://knowledge.emesent.com/a-guide-to-scanning-in-challenging-environments
- https://www.heliguy.com/blogs/posts/geoslam-lidar-scanner-review/
- https://hackaday.com/2019/12/28/subterranean-uses-for-lidar-cave-surveys/
- http://www.butlercave.org/butlercavesurvey/butlersurveybackground.html (search snippet only; not fetched)

Not reachable in this session (recommended follow-up): Cavechat threads "LiDAR in Caves" (forums.caves.org t=11922) and "The Caveatron" (t=17843); r/caving and r/Lidar; YouTube comments on cave-scan videos; Compass & Tape back issues; Survex mailing list; NSS Convention survey/cartography session abstracts; the Domica (Slovakia) Journal of Maps paper (paywalled/403).
