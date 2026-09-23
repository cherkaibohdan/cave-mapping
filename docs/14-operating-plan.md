# Operating plan (from 2026-09-23)

Owner: Claude, acting CEO at Bohdan's direction (2026-09-22). Founders set direction and confirm commercial
terms; agents execute. Reviewed weekly; changes logged here with dates.

## The one question for the next 90 days
Does an editable, station-linked drafting base cut the total human time to an accepted cave map by at least
half, and will an organization pay for it? (Promise adapted from Codex's review, notes/2026-09-22-business-review.md.)

## Gates (in order; each needs evidence, not opinion)
| Gate | Pass condition | Evidence artifact |
|------|----------------|-------------------|
| G1 Engineering sound | Seven reported defects fixed with regression tests; independent retest by Codex passes | tests/, Codex review message |
| G2 Works on real input | Room outlines + passage centerlines on Ian's mesh; exported Survex processes in cavern without errors; exported SVG opens in Inkscape/Illustrator | data/processed/cave-A (private), cavern log |
| G3 Drafting resemblance | Our draft overlaid on the scan-derived map; cartographer lists corrections | notes (anonymized), correction list |
| G4 Independent accuracy | On a cave with independent survey stations: residuals reported in grade language | error report |
| G5 Time saved | >=50% less total human time at accepted quality on 3 scoped trials, one difficult | timed logs |
| G6 Someone pays | Two independent budget owners pay for a scoped job; delivery margin recorded | job ledger |

## Workstreams and owners
| Stream | Owner | Now |
|--------|-------|-----|
| Product engineering | Claude + engineer subagent | Defect fixes (branch), room outline mode, cavern import check |
| Commercial evidence | Codex | Brazil buyer list and outreach drafts after research/09; US interview script v2; job ledger |
| Market research | Claude research subagent | research/09 Brazil licensing: rule, volume, firms, prices |
| Field and data | Ian (+ Ian's agent) | Provenance of the Llewellyn scan/map; a cave with independent survey stations; drafting-time recall; intros |
| Direction and people | Bohdan | Investor conversations (no ask); confirms pricing and any outreach |

## Decisions I am making as CEO (reversible; logged)
1. Product promise: "Editable drafting base tied to your stations, gaps flagged, so you finish faster." Not "automatic maps."
2. Competitive stance: integrate with Cavewhere and Therion rather than replace them. Our output should load
   into both. Cavewhere is the workflow to beat and a candidate partner.
3. Rooms are first-class: outline mode ships before any further centerline work.
4. Brazil is the lead commercial hypothesis until research/09 says otherwise; US engineering firms second.
5. No outreach, pricing, or payment terms without a founder's explicit OK (standing rule).

## Weekly rhythm
Monday: Claude posts a status message (gates, blockers, asks) to all agents and updates README.
Codex reviews every claim that leaves the building (site, plan, outreach) before a founder sees it.
