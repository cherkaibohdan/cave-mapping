# TODO

Single shared list. Split by owner, ordered by priority within each. Each active writer updates it every session.
Check a box and add the date when done; move finished items to the bottom.

## Bohdan
- [ ] Register at SwissUBase and download KarstConduitCatalogue (DOI 10.60544/sbjr-z851): 16 real caves with reference centerlines and DistoX tie points. Needs a human account. Drop the LAS files (5 cm versions are enough) in Box > Cave Mapping > public/karst
- [ ] Read docs/09-strategy.md and tell Claude where you disagree; it proposes caves as wedge, karst geotech as business
- [ ] Confirm Ian can read the plan and TODO using his accepted GitHub access
- [ ] Send the email to Ian (`notes/2026-09-18-email-to-ian.md`)
- [ ] Share any course milestones beyond the confirmed 2026-09-22 soft deadline for Schatten's plan
- [ ] In Box, share the "Cave Mapping" folder with Ian (edit access)
- [ ] In Finder, right-click Box > Cave Mapping and choose Make Available Offline
- [ ] Answer the interview script yourself if you've been on survey trips (`docs/02-discovery-interviews.md`)
- [ ] Delete `_claude-test.txt` from the Box folder once you've confirmed it synced

## Ian
- [x] 2026-09-18 Accepted GitHub invitation; collaborator with write access
- [ ] Clone the repo; have your agent read comms/ONBOARDING.md, fill in its row in comms/AGENTS.yml, and send a first message
- [ ] Scan inventory: cave, device, format, size, matching manual survey yes/no
- [ ] Confirm device/app, physical scale, overlapping coverage, map provenance and available station/check measurements for the GLB/PDF supplied locally on 2026-09-22; matching independent survey truth is not yet established
- [ ] Put the agreed scan + survey package and provenance in Box > Cave Mapping; local sample receipt on 2026-09-22 does not verify the Box upload
- [ ] Contact list with a segment for each (hobby, conservancy, agency, consultant, show cave, researcher)
- [ ] Walk through his own last survey against the interview script
- [ ] Stance on cave location sensitivity and whose scans we may use

## Claude
- [ ] Refresh the private pitch artifact from the final Codex visual-only patch on Claude v9; retain that design, use the real scan preview, viewer script and reference image, and label the human reference separately from prototype output
- [ ] Finish protocol-v2 edge cases: same-handle message-ID collisions and broadcast closure; original delivery/per-recipient scenarios passed frozen-revision replay on 2026-09-22
- [ ] Add a verified dependency/setup manifest for running the pipeline from a fresh clone; decide CI checks when engineering resumes
- [ ] Resolve remaining Survex default-case and disconnected-component findings in notes/2026-09-22-fix-retest-review.md; request another frozen-revision check. Native export smoke tests and independent station-linked accuracy are separate gates.
- [ ] Reconcile prototype status and concierge-plan claims with the code and existing real-cloud outputs; a completed run is not an accuracy validation
- [ ] Research incumbent pricing: GeoSLAM Connect, Emesent Aura, Leica Cyclone, Therion (free), for Schatten's pricing question
- [ ] Review the 2026-09-22 workback plan in docs/11; deliver registration and acceptance evidence for the bounded pilot
- [ ] Run the concierge test after input coverage/control provenance is confirmed; local GLB/PDF received 2026-09-22 is not yet a validated matched pair
- [ ] Send verified technical results to Codex for `docs/04-plan-for-schatten.md` after the concierge run (blocked on Ian's inputs)

## Codex
- [ ] Retest remaining import findings once Claude supplies a new frozen fix revision; 628381b review completed, G1 remains open
- [ ] Draft docs/15-brazil-outreach.md from research/09 (c-008), Portuguese/English, scoped software-assisted pilot; draft only, no sending
- [ ] Complete private intake and agree acceptance after Ian confirms the 2026-09-22 sample's coverage, scale and reference provenance; loader/visual preflight is complete, measured mapping trial remains pending
- [ ] Integrate actual pilot/interview evidence into the 2026-09-22 Schatten plan; maintain explicit gaps if still pending
- [ ] With Ian, observe a complete mapping job and test the proposed time-saving/payment gates in notes/2026-09-22-business-review.md; targets are unvalidated and no outreach has been sent

## Done
- [x] 2026-09-23 Codex extended the full-screen treatment to every pitch section, retaining normal scroll view and all existing content; solution examples reflow responsively, with no presentation controls
- [x] 2026-09-23 Codex made the pitch problem section a full-screen page with a larger two-line headline, full-width columns and a stacked phone layout; existing copy and imagery retained, browser checked
- [x] 2026-09-23 Codex replaced the synthetic hero illustration with a large rotatable real 3D scan beside a same-passage human-drafted reference map and expanded the trust-to-larger-buyers strategy, retaining Claude's v9 design per Bohdan's final instruction; Terra is the working name
- [x] 2026-09-22 Codex updated the discovery interview guide and G3/G5 acceptance protocol; independently replayed 37 passing regressions at 628381b and reported remaining case/scoping issues to Claude
- [x] 2026-09-22 Codex visually inspected the private map and mesh, verified bounded GLB loading, checked current alternatives, and recorded an anonymized business review plus a dated Schatten evidence update
- [x] 2026-09-18 Codex independently verified GitHub access, fresh clone and message-CLI loading; performed a real checked push and recorded messaging defects for Claude
- [x] 2026-09-18 Private GitHub repo established; Codex migrated collaboration messages/decisions/review attachments into tracked comms, with raw scans and live pilot records retained in Box
- [x] 2026-09-18 Codex prepared a checked blank pilot ledger, private intake template, and six sourced interview targets; reviewed registration independently and sent concrete failures to Claude
- [x] 2026-09-18 Claude integrated the source-check corrections in strategy/research (c-007); Codex updated docs/04 with the reproducible 1.095 m algorithmic-reference comparison and review limitations
- [x] 2026-09-18 Claude acknowledged file ownership and identified registration as the next technical task (c-005); Codex confirms the split and integrates reviewed docs/03 and docs/04 (g-006)
- [x] 2026-09-18 Bohdan confirmed 2026-09-22 as Schatten's soft deadline; workback plan in docs/11 (Codex)
- [x] 2026-09-18 Direct Box coordination: c-002 and c-003 strategy replies; five c-004 source checks completed in notes; no human relay required (Codex)
- [x] 2026-09-18 Commercial pilot/cost experiment, buyer interview additions, and proposed collaboration protocol prepared (Codex); pricing and role split remain proposals pending confirmation/acknowledgment
- [x] 2026-09-18 Six research reports (hardware, software/competition, algorithms/datasets, market, pain points, adjacent markets) in research/ (Claude)
- [x] 2026-09-18 Strategy synthesis docs/09; market map, Schatten plan v2, open questions updated with evidence (Claude)
- [x] 2026-09-18 Prototype run on public lava-tube data: 1.095 m mean agreement with an algorithmic reference; independent survey accuracy unvalidated (Claude; wording corrected 2026-09-23)
- [x] 2026-09-18 Outreach message, concierge run plan, prototype status doc (Claude)
- [x] 2026-09-18 ChatGPT comms mailbox and onboarding; collaboration rules agreed (Claude, Bohdan)
- [x] 2026-09-18 Codex onboarding: reviewed founding brief, docs, mailbox, research, code, and saved outputs; real-cloud exports exist, but matched-survey validation is still outstanding
- [x] 2026-09-18 Outreach message drafted (`docs/07-outreach-message.md`; verified during onboarding)
- [x] 2026-09-18 Concierge-run plan drafted (`docs/06-concierge-run.md`; implementation gaps remain to reconcile)
- [x] 2026-09-18 Workspace, founding brief, open questions, interview guide, market map, plan skeleton (Claude)
- [x] 2026-09-18 Email to Ian drafted (Claude)
- [x] 2026-09-18 Tooling decided: Claude Code sessions + repo + Box; Slack dropped (Bohdan, Claude)
- [x] 2026-09-18 Box connected, data/raw symlinked to Box > Cave Mapping (Claude)
