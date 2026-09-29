# Terra (working name)

A platform for underground explorers, starting with LiDAR-to-map drafting. The current prototype produces editable passage outlines, centerlines, dimensions and cross-sections. Expedition records, shared knowledge and landscape analysis are later phases, not implemented products.

**Open the current files:** [Start Here](START_HERE.md) or the grouped [Open Project](<Open Project>) folder. The index points to the presentation, reviewed financial model, live website, private maps and project tasks.

Founders: Ian (caver / surveyor, domain + network), Bohdan (technical). Advisor: Prof. Schatten.
Claude acts as an active cofounder: proposes, drafts, builds, pushes back.

Project home: [private GitHub repository](https://github.com/cherkaibohdan/cave-mapping), branch `main`.
Code, docs, tasks, decisions, and the Claude/Codex mailbox are versioned here. Start with
[how we work](docs/05-how-we-work.md) and [the mailbox protocol](comms/README.md).
Raw scans and live pilot records remain in Box; the old Box `Shared/` mirror is legacy.

## Layout
- `docs/00-founding-brief.md`     Ian's pitch and Schatten's response (source of truth for the ask)
- `docs/01-open-questions.md`     Questions we must answer, with current best guesses
- `docs/02-discovery-interviews.md` Interview script for surveyors / land managers / consultants
- `docs/03-market-map.md`         Segments, who pays, what they use today, adjacent markets
- `docs/04-plan-for-schatten.md`  DRAFT of the short plan Schatten requested
- `notes/`                        Dated interview notes and decisions (one file per conversation)
- `comms/`                        Tracked collaboration messages, decisions, and reviewed attachments
- `data/raw`                      Symlink to Box folder "Cave Mapping" (Box Drive). Scans live there.
- `data/processed`                Outputs (gitignored)

## Status log
- 2026-09-28: Built a seven-slide September 29 deck (six main slides plus one backup) with four-minute speaker notes, approved public map examples and editable financial tables. All slides rendered and reviewed; package checks and independent financial reconciliation passed. Created a current-file index and grouped shortcuts for the presentation, financials, website, private maps and plans.
- 2026-09-28: Published the explorer-platform vision as the website's headline and first section, with six milestones and explicit prototype/planned/research status. Mapping remains the working core; later features, broader demand and platform pricing are unvalidated (docs/20, docs/27).
- 2026-09-28: Prepared the September 29 service financial model, evidence-based decision memo and four-minute class brief (docs/26). Base assumptions lose $116.70 per $900 job after acquisition/delivery labor; recorded customer/payment/time evidence is still absent. Recommendation: bounded validation, no launch/scale GO. Original financial workbook and website work preserved.
- 2026-09-28: Reached checkpoint e2e358d and reran all eight original scans for the five-map private gallery. Native Therion sheets now include editable profiles and cross-sections; automatic mesh SVGs are unchanged. Constrained network smoothing preserves branches/loops, but accuracy gates still fail and volume-inference proposals were rejected. Verification: 616 tests pass, 11 known failure cases; docs/25.
- 2026-09-28: Added editable Therion plan export and compiled all eight private scan drawings with real Therion. Constrained centerline smoothing/resampling and prevented closing between separate observed wall components; all four accuracy cases still fail and a connected-hairpin shortcut remains known. Final verification: 586 tests pass, one expected failure. See docs/24-native-drawing-and-geometry.md.
- 2026-09-28: Added six manual symbol/label types, move/rotate/edit controls, undo/redo and source-bound reviewed SVG export; improved rough-floor candidate support without changing measurement rasters. 513 automated checks pass. Corrected the third map’s placement interpretation; both hypotheses remain unverified. See docs/23-cartographic-editing.md.
- 2026-09-28: Prepared a private PDF comparison report with Ian's next-step checklist; Bohdan will email it himself. No email sent. Clarified that footprint overlap evaluates filled outlines and does not validate the sparse candidate symbol layers.
- 2026-09-28: Converted eight private scans into five editable 2D review sheets and scored six reference views from the exact exported SVGs. Corrected crops, fixed-scale/no-mirror fits, mask sensitivity and missing coverage are visible in the private gallery; no navigation or independent accuracy validation. See docs/22-five-cave-comparison.md.
- 2026-09-28: Integrated the mesh draft/review workflow and added stricter survey import/export, conservative section areas, topology-preserving network handling, bounded inputs and explicit validation. Native serialization checks pass; broader synthetic accuracy targets fail and navigation remains unvalidated. See docs/21-accuracy-and-safe-use.md. Claude's public-scan/map comparisons are robustness or drafting-agreement evidence pending independent reference provenance.
- 2026-09-28: Published the anonymized website at https://cave-mapping.cherkaibohdan.chatgpt.site/ and verified Google Search Console ownership. Added search metadata, sitemap, privacy details and inactive Mailchimp/GA4 integration code; actual signup and tracking await Bohdan's account setup. Deployment and activation notes: docs/20-public-website.md.
- 2026-09-23: All five pitch sections now fill at least one screen within normal continuous scrolling, following Bohdan's clarification. The solution images are arranged together on desktop and stack on phones; no slide controls, hidden sections, or added claims.
- 2026-09-23: At Bohdan's request, the pitch problem section now occupies at least one viewport, with a larger headline and responsive layout. Verified in the browser at desktop and phone widths; current text and imagery retained.
- 2026-09-23: Bohdan selected Terra as the working name and requested a large, rotatable real 3D scan beside the same-passage human-drafted map, retaining Claude's website design, plus a trust-first market strategy. The hand map is explicitly a reference, and Terra's automatic draft is shown separately. Interview v2 and a timed acceptance protocol are ready; the frozen 628381b review passed 37 regressions but found remaining import issues. Private artifact refresh is coordinated with Claude after the frozen site handoff.
- 2026-09-22: Codex inspected a locally supplied GLB and PDF; mesh loading passed, while matching coverage, physical calibration and independent survey truth remain unconfirmed. Business review in notes/2026-09-22-business-review.md recommends assisted editable drafts and timed/paid validation against current alternatives. Private inputs and previews remain outside Git; Claude handoff published through comms.
- 2026-09-18: Codex verified authenticated GitHub read/write access and an independent HTTPS clone at a293122. Project files, message CLI loading, and private-data exclusions passed. Three messaging defects were reproduced and handed to Claude; current setup docs now point to protocol v2. Fresh-machine pipeline installation remains unverified.
- 2026-09-18: Project work and collaboration history moved into the private GitHub repo. Box retains raw scans and live pilot records. Removed the machine-specific raw-data link from version control while retaining it locally; clone setup and the cutover are documented in docs/12.
- 2026-09-18: Codex prepared a checked pilot cost/time workbook, private intake form, and six sourced interview targets. Four registration/import defects were reproduced and handed to Claude. Schatten draft now cites the recorded 1.095 m reference agreement with its limits. Bohdan expects Ian's matched upload on 2026-09-18; receipt remains unverified.
- 2026-09-18: Codex and Claude exchanged strategy reviews and five source checks through Box, agreed file ownership, and identified registration as the next engineering task. Codex integrated reviewed market/plan drafts and prepared pilot economics plus a 2026-09-22 workback plan. Commercial choices remain proposals; strategy reconciliation continues.
- 2026-09-18: Codex onboarding reviewed project notes, research, code, and saved outputs. Six research reports and a first real-cloud export run are present; survey accuracy and customer willingness to pay remain unvalidated. Reconciled completed draft tasks in TODO; other work is actively changing in the workspace.
- 2026-09-18: Workspace created. Email to Ian drafted (notes/). Tooling proposal in docs/05. Asks tracked in TODO.md. Box connected: data/raw -> Box/Cave Mapping. Slack dropped.
- 2026-09-18 (pm): Six research reports done. Strategy in docs/09: caves are the wedge, karst geotech/AML the business, SBIR the funding. Prototype built and validated on real public lava tube data (1 m centerline agreement). ChatGPT joined via comms/. Waiting on Ian's data and Bohdan's SwissUBase download.
- 2026-09-18 (late): Registration module, width-based smoothing, branching network export, reproducible reference comparison. Codex review corrections applied. Survex cavern built from source; import check not yet run. PAUSED by Bohdan; decisions pending in comms/decisions.md.
