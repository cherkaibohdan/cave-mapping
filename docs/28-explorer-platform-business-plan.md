# Terra business plan v3: the underground explorer platform — 2026-09-28

**Decision (Bohdan, 2026-09-28):** this replaces "per-job mapping for organizations" as the lead direction and
the website leads with it. The per-job mapping service ([docs/26](26-september-29-business-decision.md)) stays as
a revenue and data experiment for the core technology. Phases, competitor evidence and publication limits:
[docs/27](27-explorer-platform-vision.md) (Codex). This doc adds the business case, the access model, the
differentiation and the validation plan. Everything below is a hypothesis unless it cites evidence.

## One line
Terra is the map of what's underground: turn your scan into a real map, keep a record of every trip, and find
places worth exploring, with access you earn instead of access you have to know someone for.

## The problem
- **Underground exploration is gatekept.** Caving, mine exploration and underground urbex run on private
  knowledge: club membership, trip reports passed hand to hand, maps in someone's drawer. Newcomers struggle to get
  in, and knowledge is fragmented and lost when people leave. (Bohdan and Ian's direct experience; to be measured
  in interviews.)
- **The gatekeeping exists for real reasons.** Vandalism and looting, landowner closures, rescues of unprepared
  visitors, and bat protection (white-nose syndrome closures). US federal law keeps federal cave locations
  confidential (Federal Cave Resources Protection Act, 1988). Any product that simply publishes locations will be
  fought by the people who hold the knowledge.
- **Mapping is still the bottleneck.** Scans take minutes; turning them into a usable map takes a skilled person
  days. Without maps, trip records and shared knowledge have nothing precise to attach to.

## The insight that makes this work: earned access
Replace informal gatekeeping with a system that does the same protective job at scale:
- **Private by default.** Your maps, notes and routes are yours. Exact locations are never public.
- **Trust tiers.** Verified trips, mentor or club vouching, and contribution history unlock more detail over time,
  the way clubs already vet new members.
- **Contributor control.** Whoever records a site decides who sees what, and at what precision (the iNaturalist
  geoprivacy idea, applied per record; see docs/27).
- **Permission and conservation fields built in.** Land status, landowner permission, closures and decontamination
  reminders travel with every record.

This turns the community's main objection into our feature. It is also the clearest difference from existing tools.

## Product: five layers on one core
| Layer | What it does | Status | Differentiates us from |
|---|---|---|---|
| 1. Map | Scan to editable plan, profile and sections | Prototype working on 10 real scans | Manual drafting; CaveWhere/Cave Outliner (manual or partial) |
| 2. Log | Checkpoints, notes, photos, route history on your own maps | Planned | caves.app logs trips but has no scan-derived maps |
| 3. Share | Groups, clubs and mentors with earned access and fuzzed locations | Planned | GrottoCenter (directory) and forums (no access model) |
| 4. Discover | Sinkhole and depression candidates from public surface LiDAR | Research spike | Nothing consumer-facing found yet; also sells to karst engineers |
| 5. Plan | Geology and mapped features suggest where passages may continue | Research | Expert judgment only today |

Guardrails: no "safe route" or "dig here" guarantees; candidates are leads for expert, permitted field checks.
Urbex features cover legal access only; we will not host trespass guidance. A trip plan with an emergency contact
("callout") is a natural safety feature for layer 2.

## Who it's for
- **Users:** cavers (NSS ~8,000 members plus unaffiliated cavers), mine explorers, underground urbex explorers,
  geology students, and newcomers who cannot find a way in. Combined size is unknown and is the first number to
  measure. (research/04 for caver counts.)
- **Group payers:** grottos and clubs (member tools, shared maps, vetting), university caving and geology groups.
- **Organization payers:** agencies, show caves, consultants (per-job maps, docs/26) and karst engineers or road
  departments (sinkhole candidate data).

## Business model (hypotheses, no prices published)
- **Free:** map a limited number of your own scans; private log.
- **Explorer Pro (subscription):** unlimited maps, offline use, Discover layers, full route history, survey-format
  exports. Benchmark: outdoor map apps such as Gaia GPS use free-plus-paid-layers models (docs/27). Price set by
  interviews, not assumed.
- **Club plan:** shared maps, member management, vouching tools.
- **Services and data:** per-job mapping (docs/26) and sinkhole candidate data for engineering and agencies.
- **Why it can compound:** every mapped site and trip record makes the platform more useful to the next explorer,
  while access controls stop it from becoming a looting map.

The Sept 29 financial model is service-only (docs/26). A platform model needs measured user counts, conversion and
retention before any revenue is projected; do not add subscriber revenue from assumptions again (see
notes/2026-09-28-financial-model-review.md, finding 1).

## Why us
- The only working automatic scan-to-cave-map pipeline we found (research/02, docs/22 results).
- Ian is inside the community, with real scans, maps and relationships with the people who hold the knowledge.
- Phone LiDAR has put scanning in every explorer's pocket; the map step is what's missing.

## Validation plan (next four weeks)
| Test | Pass signal | Date |
|---|---|---|
| 30 explorer interviews across caving, mine exploration and urbex | Clear shared pain around access and mapping; how they find places today; what they pay for now | Oct 15 |
| Earned-access concept shown to 3 grottos or clubs | At least 2 willing to pilot it; objections recorded | Oct 15 |
| Waitlist and price test on the public site | Signups and stated willingness to pay at tested prices | Oct 22 |
| Prototype: scan to map plus notes and checkpoints on your own map | 3 outside explorers complete it on their own trip | Oct 15 (course checkpoint) |
| Sinkhole spike: depression detection on one Texas county of public LiDAR | Ian confirms flagged features match known sinkholes and caves | Oct 22 |

## Risks
| Risk | Mitigation |
|---|---|
| Caving community rejects a location platform | Private by default, earned access, club tools; talk to grottos before building sharing |
| Legal exposure (trespass, injury, dig advice) | Legal-access only, permission fields, no safety or dig guarantees, terms reviewed before sharing launches |
| Hobbyists will not pay | Club and organization revenue plus data services; measure before projecting |
| Cold start: an empty platform | Start single-player (maps and logs are useful alone); seed with Ian's network |
| Scope: five products, two founders | Build layers in order; each must pass its test before the next |
| Existing tools (caves.app, GrottoCenter) | Integrate or import where possible; compete on maps and access, not on logs |
