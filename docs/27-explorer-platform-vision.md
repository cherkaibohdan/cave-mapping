# Explorer-platform direction — 2026-09-28

Bohdan proposed a broader product around the mapping technology: scan-to-map first, followed by checkpoints/notes, route history, known cave and underground-urbex records, surface-LiDAR/sinkhole analysis, and geology-informed exploration or potential dig planning. He likened the community component to iNaturalist and identified restricted access to knowledge as a problem to investigate. When asked whether this should appear on the public website, he explicitly chose **“Show it as a phased vision.”**

This confirms the public product direction, not market size, payment demand, a release schedule, or permission to publish private locations. Only the map-drafting prototype currently exists.

Bohdan subsequently specified that this vision must **lead** the website. Version 2 therefore opens with “Tools for underground explorers,” places the phased vision before the milestones and mapping details, and describes mapping as the first working technology. Claude's later business-plan proposals are in docs/28; specific subscription tiers, earned-access mechanics and later dates are not confirmed by this instruction.

## Phases and proof

1. **Usable maps — prototype.** Editable outlines, profiles, cross-sections and manual symbols. Next proof: surveyor acceptance, independent measurement checks and full finishing-time comparison.
2. **Expedition records — planned.** Checkpoints, field notes and route history linked to the map. Next proof: people can reliably record, retrieve and reuse these observations across real trips. No underground GPS positioning capability is assumed.
3. **Shared underground knowledge — planned.** Cave and underground-urbex records with contributor-controlled access. Exact locations should be private by default unless their owner chooses appropriate sharing. Next proof: useful contributions, traceable corrections and workable access/privacy controls. Openness of general knowledge and disclosure of exact locations are separate choices.
4. **Landscape analysis — research.** Surface LiDAR, possible sinkholes, geology and mapped features produce leads and hypotheses for expert-led exploration planning. Next proof: independent field checks measure whether the suggestions are useful. A candidate is not a confirmed entrance, safe access point or excavation design.

No later dates were invented. The public milestones show the 2026-09-22 prepared research plan, 2026-09-28 map checkpoint, 2026-09-29 financial-review milestone and undated validation work. October 13 remains a proposed internal experiment review, not a confirmed course deadline.

## What existing products already cover

Primary sources checked 2026-09-28:

| Product | Officially described features | Implication for our test |
|---|---|---|
| [caves.app](https://caves.app/) | Free cave trip logs, reports/photos, statistics, friend feed, personal cave map and export; activities private by default. | Notes, trip history and cave social features already have a direct baseline. |
| [GrottoCenter](https://github.com/GrottoCenter) | Collaborative cave-information database and API projects. Its [sensitive-cave policy](https://blog-en.grottocenter.org/2022/09/protection-of-sensitive-caves-on.html) describes disclosure controls with national federations. | A directory alone is weak differentiation; investigate interoperability and contributor expectations. |
| [TopoDroid](https://github.com/marcocorvi/topodroid) | Android cave surveying; the [manual](https://raw.githubusercontent.com/marcocorvi/topodroid/master/manual.pdf) includes stations, sketches, notes, photos and audio comments. | Map-linked field records overlap established survey workflows. |
| [Gaia GPS](https://help.gaiagps.com/hc/en-us/articles/115003524547-Membership-Options-Free-Premium-and-Premium-with-Outside) | Free waypoints, tracks, photos and recording/sharing; paid features include offline maps and additional map layers. | Outdoor freemium models exist, but do not establish demand for our underground platform. |
| [iNaturalist](https://www.inaturalist.org/pages/what%2Bis%2Bit) | Community observations, identification and shared projects; [free and nonprofit](https://help.inaturalist.org/en/support/solutions/articles/151000189329-is-inaturalist-free-are-there-any-subscription-costs-to-use-it-). | Useful community-design analogy, not evidence for a paid subscription business. |

iNaturalist's [geoprivacy model](https://help.inaturalist.org/en/support/solutions/articles/151000169938-what-is-geoprivacy-what-does-it-mean-for-an-observation-to-be-obscured-) separates coordinate visibility from observation visibility. Private coordinates do not make the whole observation private. A private expedition workspace needs record-level access decisions of its own.

**Inference to test:** our strongest connection could be scan → reviewed editable map → map-linked observations → expedition history → selectively shared leads. A broader combined audience remains a hypothesis. These sources do not establish its size, switching behavior, paid conversion or retention.

## Financial implications

The [September 29 model](26-september-29-business-decision.md) covers scoped map delivery only. It remains a useful cost experiment for the core technology; it is not a forecast for the wider platform.

Before adding platform revenue, observe how frequently explorers return, what they use now, which map-linked feature changes their workflow, and whether anyone pays. Record the added costs of storage, field workflows, permissions, moderation, support and geological review. Do not count community participation or a larger addressable audience as paid demand. Platform pricing remains undecided.

Public website copy keeps the milestone and vision qualitative. Internal pricing, losses, margins, experiment caps, private maps, cave identities and coordinates remain outside the publication.
