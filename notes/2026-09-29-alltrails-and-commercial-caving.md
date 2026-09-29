# AllTrails as a model, and commercial caving companies as customers

Date: 2026-09-29. Author: Claude, at Bohdan's request after the deck v5 session.
Status: working note. Facts carry URLs; anything marked **[assumption]** or **[unverified]** is ours.

Two questions from Bohdan:
1. Compare Terra to AllTrails. What can we take from them?
2. Big caving companies: how do they map, how do they decide where to go, and could we work with them?

---

## 1. AllTrails

### What they are, in numbers
- Freemium app: free tier, AllTrails+ at ~$36/yr, and since June 2025 a "Peak" tier at $80/yr with
  AI custom routes, trail conditions (15 weather factors, 10M+ datapoints), community heatmaps and
  plant ID ([GearJunkie](https://gearjunkie.com/technology/alltrails-debuts-peak-tier-6-new-features),
  [Garmin Rumors](https://garminrumors.com/another-day-another-ai-powered-subscription-alltrails-introduces-peak-membership-for-80-year/),
  [AllTrails help: Trail Conditions](https://support.alltrails.com/hc/en-us/articles/36933535617300-Trail-Conditions),
  [AllTrails help: Heatmaps](https://support.alltrails.com/hc/en-us/articles/36898308536852-Community-Heatmaps)).
- Scale: "more than one million subscribers and tens of millions of active users"; $3M seed then $75M
  from Spectrum Equity; growth came from mobile-first SEO turning trail pages into app installs, and
  from widening the audience from backcountry hikers to casual walkers
  ([RevenueCat interview with CEO](https://www.revenuecat.com/blog/growth/alltrails-product-channel)).
- Secondary sites claim ~2.1M paid users and $112M FY2025 revenue
  ([Canvas Business Model](https://canvasbusinessmodel.com/blogs/how-it-works/alltrails-how-it-works)) **[unverified; not a primary source, do not quote]**.
- Content origin: every trail started as user-generated, then a staff team curates "verified" trails;
  reviews, photos and conditions come from users
  ([AllTrails review guidelines](https://support.alltrails.com/hc/en-us/articles/360049572052-What-are-the-trail-review-guidelines-)).

### What they get right, and what we should copy
| AllTrails move | Why it worked | Terra equivalent |
|---|---|---|
| Free record of *your* activity first; pay for offline maps and planning | Free tier is the acquisition engine; the paid feature is the one you need on the day of the trip | Free: your own scans, maps, trip log. Paid: offline maps underground, export, leads layer |
| Trail page = SEO landing page | Millions of public pages, each a search hit, each an install prompt | **Cannot copy directly.** Cave locations are sensitive. Public pages only for show caves, already-public caves, and regions. Our organic channel must be clubs and grotto referrals, not Google |
| User content, then staff verification | Cheap coverage, trusted labels | Same shape as our map review loop: AI draft, member corrections, surveyor confirms. Show the "verified" state in the UI (we did on deck slide 6) |
| Land-manager program: 600+ agencies, alerts, edited descriptions | Turns critics into partners; Olympic NP saw a 66% drop in SAR incidents on two problem trails and 62% across AllTrails routes since 2021 ([AllTrails Public Lands case study](https://publiclands.alltrails.com/case-studies/fewer-search-and-rescue-incidents)) | Do this from day one with conservancies, NSS grottos, NPS/USFS cave programs: closures, permit rules, WNS decon notes attached to the record. This is our "earned access" slide made concrete |
| Trail Conditions and heatmaps as premium data | Data no single user could collect | Water level / flood reports, airflow leads, surface LiDAR sinkhole candidates: the same pattern, underground |
| Custom routes and AI planning as the $80 tier | Planning is worth more than logging | Planning a cave trip (which route, how long, what gear, who has been) is the analogue. Later |

### What they get wrong, and what we must avoid
- Crowd-sourced routes are unreliable; SAR teams complain about hikers following bad AllTrails lines,
  and its 2025 AI routing drew explicit warnings from BC AdventureSmart
  ([National Observer](https://www.nationalobserver.com/2025/06/17/news/alltrails-ai-tool-search-rescue-members),
  [InsideHook](https://www.insidehook.com/adventure/experts-concerns-ai-generated-hiking-routes),
  [trailhiking.com.au](https://www.trailhiking.com.au/navigation/issues-with-alltrails/)).
- Land managers see damage from social trails that only exist because an app shows them
  ([OSM US Trails Working Group](https://lists.openstreetmap.org/pipermail/talk-us/2021-October/021306.html)).
- Underground the same failure kills people and closes caves. Consequences for Terra:
  1. No AI-suggested route without a human confirmation state visible in the UI. Same rule as maps.
  2. Location precision is a per-record setting owned by the contributor or land manager, never global.
  3. The cave record shows closures and permits before it shows the map. AllTrails added this
     retroactively; we build it in.
  4. Measure what AllTrails measured: incidents and closures on caves in Terra vs. not. A "fewer
     rescues" case study with a grotto or a state park is the single best sales asset for clubs.

### The uncomfortable comparison
AllTrails' audience is every person who walks outside. Ours is tens of thousands worldwide. We
cannot win on volume, so the platform is distribution and the money comes from maps and data
(docs/28). AllTrails confirms one thing for us: people pay ~$36-80/yr for the app they open on
trip day, and offline maps are the hook. That supports the Explorer Pro hypothesis at $40/yr.

---

## 2. Commercial caving companies

"Big caving companies" fall into three groups. Different maps, different decisions, different asks.

### 2a. Show caves (tourist caves)
Who: ~100 NCA members in the US, >1,200 worldwide, ~€2B sector (docs/03, research/04). Largest
operators: Postojna (Slovenia) ~600k visitors and ~€25M turnover in 2022
([STA](https://english.sta.si/3120715/postojna-cave-to-welcome-600-000-visitors-in-2022));
Herschend Family Entertainment, which started with Marvel Cave in 1950 and now runs 24 properties
([HFE history](https://www.hfecorp.com/about/history/)); Natural Bridge Caverns (TX, family-owned);
Cumberland Caverns (TN, 27+ miles of passage, walking + adventure + overnight tours)
([Cumberland Caverns](https://cumberlandcaverns.com/plan-your-visit/what-to-expect/)); Luray, Ruby Falls, Kartchner (AZ state park).

How they map and decide where to go (evidence):
- **Exploration is done by the owners and volunteer cavers, with classic survey.** Natural Bridge
  Caverns' owners Brad and Travis Wuest led the 2019 push that found 600 ft, then 1,600+ ft of new
  passage, the largest find since 1967; they brought in speleologist Bill Steele's team for
  "surveying, mapping and sketching each passage" plus LiDAR and photogrammetry of two areas
  ([KSAT 2019](https://www.ksat.com/news/2019/05/14/explorers-discover-new-passage-at-natural-bridge-caverns/),
  [NBC exploration blog](https://naturalbridgecaverns.com/exploration-team-finds-new-chambers/),
  [Wikipedia](https://en.wikipedia.org/wiki/Natural_Bridge_Caverns)).
- **Where to go = leads.** They chase "leads (possible passages)" flagged during earlier trips and
  annotate "each landmark, formation, water feature and directional changes" so the next team can
  navigate ([NBC new phase of discovery](https://naturalbridgecaverns.com/new-phase-of-discovery/)).
  That is exactly the "open lead" pin on deck slide 6.
- **Surface clues and drilling.** NBC's Hidden Passages were found in 1967 by test drilling that hit a
  void 90 ft down; a camera confirmed it, then the shaft was reamed to 22 in and people were lowered
  ([Wikipedia](https://en.wikipedia.org/wiki/Natural_Bridge_Caverns)). Their 2022 target, "Wild Cave,"
  was found because steam rose from a crack in 2019; surveys then showed the two caves were close
  ([KSAT 2022](https://www.ksat.com/news/local/2022/06/01/near-16-hour-expedition-comes-up-just-short-of-connecting-natural-bridge-caverns-to-newly-discovered-cave/)).
- **Geophysics for the unexplored side.** A 2007 electrical-resistivity survey at Kartchner Caverns
  showed the known cave as resistive bodies and "unexplored regions... appeared to have voids, and
  possibly larger than anything that has already been mapped" (a "West Wing" anomaly); the method
  is hard in limestone (resistive target in a resistive host)
  ([hydroGeophysics](https://www.hgiworld.com/geophysical-services/groundwater/karst-investigation/),
  [NCKRI geophysics service](https://nckri.org/about/technical-services/geophysics/)).
- **Scans are bought for infrastructure, not exploration.** Capricorn Caves (AU) scanned to engineer
  bridges and boardwalks and to replace a 1968 hand map; Blanchard Springs was scanned by CAST for
  USFS site improvements (research/04 §5). Payment is event-driven: a rebuild, a new route.

Why a show cave would pay Terra:
1. **Discovery to map in days, not seasons.** After a find, the map is the bottleneck for deciding
   whether a passage can become a tour (dimensions, floor, ceiling heights, distance to the existing
   trail). A phone scan on the trip and a draft plan/profile/cross-sections that week is a real
   product for them. This is the per-job mapping service with a clear buyer.
2. **Trail engineering.** Same deliverable Capricorn bought: as-built geometry for boardwalks,
   lighting, and rockfall review, exported to CAD/SVG.
3. **Lead management.** A private Terra record of the whole system with leads, trip logs and
   surveyed vs. unsurveyed passage is what NBC does today with annotations and blog posts.
4. **A public-facing map they control.** Show caves are the one class of cave whose location is
   public, so they can use the Share layer without the sensitivity problem: visitor map, adventure
   tour previews, "explorers blog" content NBC already publishes.

Good first targets: Natural Bridge Caverns (actively exploring, already using LiDAR/photogrammetry
ad hoc, Texas, family decision-makers), Cumberland Caverns (27 miles, adventure tours), and one
Herschend cave to test whether a corporate operator has a survey budget. Ian may know the Wuests
or Steele through the TX/NSS network. **[ask Ian]**

### 2b. Expedition tour operators
Who: Oxalis Adventure (Vietnam), founded 2011, 500+ local staff, exclusive operator for Son Doong,
Hang En, Hang Va, Tu Lan; Son Doong capped at ~1,000 visitors/yr; Hang Va capped at 700-800/yr at
~US$334 per guest ([Oxalis about](https://oxalisadventure.com/about-us/),
[Oxalis Son Doong](https://oxalisadventure.com/cave/son-doong-cave/),
[Oxalis Hang Va](https://oxalisadventure.com/cave/cave-hang-va/)). A third-party site lists
$11.8M revenue ([ContactOut](https://contactout.com/company/Oxalis-Adventure-95580)) **[unverified]**.
Others of this type: Waitomo / Black Water Rafting (NZ), Son Doong-style operators in Mexico and
Borneo **[not researched]**.

How they map and decide: they do not. The British-Vietnam Caving Expedition (BCRA) has run 19
expeditions since 1990, explored 333 caves in Quang Binh by 2020, self-funded by the cavers, working
with Hanoi University of Science; Oxalis then builds tours on caves the expedition surveyed and the
province licenses ([Oxalis on BCRA](https://oxalisadventure.com/bcra-vietnam-30-years-of-cave-exploration/),
[Oxalis Tu Lan](https://oxalisadventure.com/cave/tu-lan-cave-system/)). Discovery is local
knowledge (Ho Khanh found Son Doong in 1990, refound it in 2008) plus expedition survey.

Why an operator like Oxalis would pay Terra: they sell scarcity and safety to ~1,000 people a year
at premium prices, and their entire product depends on maps made by volunteers with tape and
compass. A scan-to-map service after each expedition, a private system record for guides, and a
customer-facing 3D/plan view are all things they would show in marketing. The catch is that the
survey work is done by the BCRA team, so the buyer is the operator but the user is the expedition.
Pilot shape: give the expedition free Terra, charge the operator for the deliverables.

### 2c. Underground-void buyers who are not "caving companies" but decide where to dig
Already covered in research/06 and docs/28: karst geotech firms, mining (juniors digitising old
workings), abandoned-mine programs, Brazil mine licensing (research/09). Their "where to go" is
drilling, geophysics and old maps; our sinkhole-lead and scan-to-map work fits as a data supplier,
not as a platform. No change from docs/28.

---

## 3. What this changes

1. **Show caves move up the customer list for the per-job service.** They have discovery events,
   engineering budgets, public locations and owner-operators who can say yes. Research/04 priced
   them at one $10-15k project every 4-5 years; the discovery-to-map job is smaller (our $1,500-2,000
   range) and more frequent. Add 2 show-cave conversations to the Oct 15 interview target.
2. **Deck:** slide 6 (in-app view) already shows leads, review state and access rules. If we present
   to a show cave, the same slide with a public location and a "visitor map" tab is the pitch.
3. **Copy from AllTrails, in order:** land-manager program (conservancies, grottos, park cave
   programs) before growth; offline maps as the paid hook; verified-state everywhere; measure
   incidents and closures as our safety case.
4. **Do not copy:** public SEO pages per cave, AI routes without confirmation, global precision.

## Open items
- Ian: do you know the Wuests (Natural Bridge Caverns), Bill Steele, or anyone at Cumberland
  Caverns? Would a show cave let us scan a newly found passage as a pilot?
- Bohdan: decide whether show caves get their own row in the Oct 15 interview plan (docs/26).
- Claude: find primary-source numbers for AllTrails (S-1 does not exist; look for CEO interviews
  2024-2025) before any of the above goes in a deck; verify Oxalis revenue or drop it.
