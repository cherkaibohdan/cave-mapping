# Class launch checkpoint — 2026-10-19

The public explorer app is in `apps/public_explore/`. The private LiDAR, scan and survey tools remain separate. Current work is on `codex/class-launch-20261019`, based on the October 9 public app; `main` and Bohdan's most recent GitHub changes are October 5. No later pushed work was found after fetching every remote branch. Unpushed work on another computer is unknown.

## Course requirements

Current source: the October 7 BUS 3221 Managing AI syllabus supplied from Box, verified directly from `C:/Users/Admin/Documents/Codex/2026-10-18/can-you-give-me-a-prompt/outputs/Current-Course-Syllabi/BUS3221-Managing-AI-Syllabus-Box-Oct7.docx` on October 19. SHA-256: `28907e0fa9a4768c83f007f1b5c4e56375749f598c9079739e4336382946a73d`. Extracted text is `work/BUS3221-Verified-Syllabus.txt` in that school workspace. This supersedes the older source previously used here; later Canvas announcements have not been checked.

| Date | Requirement | Evidence now |
|---|---|---|
| October 15 | Complete working task, three intended users outside the team, revision, verified failure/repair, repeatable test, initial frontier results | Working software and reproduced repairs; no three outside-user tests found in the reviewed records. Automated tests are not customer tests. |
| October 20 | Segment, offer and brand connected to landing pages, ads, images/video, sales materials and follow-up; review, changed offer, publish/export, tracking; report an acquisition experiment and qualified responses | Text campaign workflow exists. This pass adds a matching image ad and private reviewed exports, stages an acquisition plan and keeps real results distinct from tests. No real delivery or qualified-response evidence established. |
| October 29 | Peer-tested sales/onboarding, customer/operator journeys, support, failure recovery, test payment | Accounts and free-beta intake implemented; peer test and payment workflow remain outstanding. |
| November 5 | Public offer, acquisition, sales, delivery, support and measurement | Temporary HTTPS class demo deployed and tested; stable production domain and mail configuration remain outstanding. |
| November 10 | Connected operations/support reporting and recovery | Basic campaign, inquiry and feedback records exist. No revenue or fulfilled sales claimed. |
| November 17 | Management reporting, consequential change, frontier results | Outstanding. Existing LiDAR ranking experiments are recorded separately in docs/31; these are not confirmed-cave accuracy. |
| December 1 / 3 | Complete draft / final package and live defense | Each student must personally use Claude Code and explain their contribution; delegated development alone does not establish this. |

The investment presentation was cancelled in the updated course context; the prior claim that it was due October 20 was stale and has been removed. The company project is 40% of the course; milestones remain required demonstrations, with the final package due before class December 3.

## What changed

- Actual Claude Code on the authorized VPS implemented the isolated campaign module and UI. Codex integrated it and independently ran the tests. The local Claude installation's sign-in was expired; the existing VPS sign-in worked. No credentials were copied between them.
- Campaigns have editable briefs, version checks, frozen reviewed public snapshots, history and export. A changed draft leaves the prior public page intact until reviewed again. Copy uses explicit templates, not a purported runtime AI model.
- Public feedback/inquiries enter the same private operator records. Qualification is an operator assessment, not a sale. Test submissions are separate from real responses; page requests are not unique users. No emails, ads, customer contacts, orders or revenue have been fabricated.
- One-time, email-bound owner invitations let the intended owner choose a password without server commands. Secrets are hashed, expire, and can be consumed once. Generated links use fragments, not HTTP query strings.
- Five reproduced defects were repaired: unseen revisions could be published; deleting a public place could erase another person's private notes/files; removed seed places reappeared on restart; notes had no edit workflow; password changes did not revoke old recovery links.
- Public removal now archives records while retaining personal journal/files. The creator can still edit their notes with stale-write protection. A withdrawn place's changed private name/geometry is not disclosed through retained records.

## Verification

67 focused tests passed together on Windows Python 3.12 and the Linux VPS (Python 3.14), including the campaign end-to-end workflow, concurrency, privacy, schema migration, backup/restore, file restrictions and password recovery. GitHub's Linux test job also passed for the release. All public JavaScript files passed syntax checks. The installed Starlette TestClient emits an httpx deprecation warning; tests pass.

The real HTTPS browser verified login and private note editing/reload. Deployed API checks verified upload/download, two entrance points and a passage, saved places, anonymous isolation, and data surviving a service restart. Those disposable ordinary-user fixtures were then removed. Campaign revision from v1 to v2, preserving v1 until review, publishing v2, feedback intake and qualification were tested in a separate localhost browser/database. Its one test response stayed separate from zero real responses. A temporary deployed administrator was rejected by automatic approval review because privileged access was not specifically authorized; the local fixture was the safer alternative. At that earlier check the invitation was unused. The later October 19 handoff audit confirms Ian completed setup; see the current owner status below.

An actual VPS data snapshot was restored into an isolated directory and passed SQLite integrity, health and public-campaign checks: six sites, one campaign, zero users, responses and uploaded files after fixture cleanup. Separate automated restore tests include an attachment. This is measured recovery evidence, not proof of handling unobserved customer data or traffic.

Final map QA found an actual intermittent USGS failure (six dynamic tiles failed; a later request for one returned 200). The repair uses the [official cached USGS terrain service](https://basemap.nationalmap.gov/arcgis/rest/services/USGSShadedReliefOnly/MapServer) for wider views, retains detailed 3DEP at closer zooms, retries transient failures twice, cancels stale work and offers a source-specific Retry control. Four Node regression checks pass; the repaired real browser view had zero failed/pending tiles. Cached relief uses GMTED2010 at small scales, correctly attributed. This improves request handling; it does not verify LiDAR coverage, underground geometry or navigation.

Current [HTTPS map](https://runner-instrument-mean-reported.trycloudflare.com/) and [beta feedback page](https://runner-instrument-mean-reported.trycloudflare.com/join.html?campaign=terra-beta). [Draft PR #7](https://github.com/cherkaibohdan/cave-mapping/pull/7) preserves the separate branch for review; no shared history was rewritten. The clone now fetches every remote branch, correcting the old single-branch visibility problem.

The VPS is reachable and has an active Claude Code subscription. The SSH user has no unattended root access, so this class-demo setup uses a loopback backend and a separate Cloudflare Quick Tunnel process. No existing trading/JARVIS service is modified. The official Cloudflare binary's published SHA-256 was verified. A temporary tunnel is for testing, has no uptime guarantee and changes hostname on restart: [provider limits](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/). A stable hostname is still needed for launch.

## October 20 demo scope

### Simplified beta verification

Actual Claude Code on the authorized VPS implemented the optional waypoint helper and simplified editor. Codex independently reviewed it, added server-side connection validation, a fictional rehearsal starter, distinct exit symbols, stale-import guards, correct edit-map focus and mobile viewport sizing. The editor keeps the essential fields visible and collapses optional mapping/access/source/publication fields. Existing freehand/imported maps and private scientific tools remain available.

85 Python tests and 14 Node checks pass locally. The browser verified two connected segments saved/reloaded with entrance/waypoint/exit roles, private note creation and actual file-picker upload, and sign-in returning to the requested practice draft. The mobile layout was inspected at 390 × 844 with no page overflow. A campaign attribution bug was reproduced and repaired: responses now retain the published offer version the visitor actually saw, including when a newer offer goes live while the form is open.

Release `2487878` is deployed at the same HTTPS hostname. All 47 deployed public-app files match their Git SHA-256 hashes. The 85 Python tests also passed on the Linux VPS (22.23 seconds); both GitHub test jobs passed. A real HTTPS rehearsal passed 18 checks: ordinary signup without reviewer access, connected private geometry, invalid-link rejection, private notes/editing, upload/download and anonymous isolation, saves/export, persistence across a service restart, and complete disposable-fixture cleanup. No test administrator or real customer record was created. All six pre-existing VPS services and both Terra services remained active.

The final live terrain-plus-karst browser view had zero failed or pending tiles. A full database/files backup was taken at `/home/tradingbot/terra/backups/20261019-062537` before replacing the release; the preceding release is available for rollback. The temporary tunnel was not restarted, preserving the class link.

Ian explicitly deferred real-user feedback on October 19 and prioritized a clean class presentation and a reliable free beta. Keep the main flow to browse, source/access information, saves, private places, notes and files. Underground mapping is an optional entrance/exit/waypoint sketch. Advanced underground LiDAR, 3D, route finding, bulk scraping, SCCI integration and paid checkout are outside this pass. Existing private mapping tools remain intact.

### Five-minute walkthrough

Owner setup is complete. Use the existing signed-in session or normal **Sign in** with the password Ian chose. The one-use invitation has been consumed and should not be reused. Direct campaign link: [October 20 caver beta](https://runner-instrument-mean-reported.trycloudflare.com/studio.html?campaign=terra-cavers-oct20). The campaign is staged privately, not published.

1. **0:00–0:40 — Audience and offer:** show the prepared brief. Say: “The audience is adult cavers planning permitted trips and keeping private trip records. Terra's free beta brings saved places, notes, files and entrance sketches together.” Show the existing public beta/map briefly if asked for product context.
2. **0:40–1:30 — Connected materials:** show the draft image and expand **Text materials** for the matching landing headline, social post, invitation and follow-up. The Terra name, colors and typography match the app; the diagram is original and labelled illustrative.
3. **1:30–2:30 — Changed offer:** change only **Offer** to “Private trip notebook — free beta”, then **Save draft**. Show the new image alongside the previous prepared version and the changed text. No public page changes.
4. **2:30–3:30 — Review and export:** review the image/text and tick the review box. Click **Export reviewed PNG** and **Export reviewed bundle**. The bundle contains the same version's SVG, brief/copy, experiment plan and results record. Export does not publish or send. Publishing is available as a separate explicit owner action; the agent has not posted this campaign.
5. **3:30–4:30 — Acquisition and tracking:** show `experiment.json` and `results.json` from the bundle. Explain the proposed 10 invitations, 3-qualified-response target and evidence-based qualification rule. Those are planning targets. Current real response and qualified counts are zero; delivered invitations and conversion are unknown, not fabricated zeros. If demonstrating the intake, submit “Class demo test” to the existing `terra-beta` page while signed in as owner and reload Studio; it is automatically marked Test.
6. **4:30–5:00 — State the gap:** “The image and text campaign workflow works, with versioned review and export. The acquisition experiment is prepared but has not been run, so there are no real qualified responses to report.”

The October 7 syllabus explicitly includes images/video; this pass supplies an original image ad, not a video. Materials are programmed templates built with Claude Code and reviewed by the operator, not runtime model output. The before/after PNGs and reviewed bundles provide an offline backup to the live walkthrough. Do not describe a local rehearsal or test response as an acquisition experiment.

### Image campaign verification

Claude Code implemented the dependency-free SVG renderer in an isolated source copy. Codex reviewed it, corrected a reproduced trailing-control-character validation defect, and integrated private image previews, versioned history and reviewed PNG/bundle export. Existing published snapshots are not regenerated; installing the code does not add an unreviewed public image. The prepared acquisition campaign remains unpublished and existing operator edits are preserved by the staging command.

132 Python tests, 14 Node checks and JavaScript syntax checks pass locally. Tests cover matching visual/copy versions, stale review rejection, frozen public assets, legacy snapshots, private preview/history access, export without publishing, idempotent private staging and real/test/version count separation. The actual localhost browser saved a revised offer, showed both image versions, and exported a 1200 × 1200 PNG without publishing. Independent raster exports of both SVG versions were also inspected visually.

Release `0b0652b` is deployed; all 52 public-app files match Git hashes, and both GitHub CI jobs passed. The 60 targeted image/marketing tests also passed on VPS Python 3.14. Six HTTPS checks verified health, existing beta access, no unreviewed legacy image, the new campaign/image staying unavailable publicly, and an administrator-only preview rejecting anonymous access. The pre-deployment public snapshot hash is unchanged. All six existing VPS services and both Terra services remain active. A full pre-release backup is at `/home/tradingbot/terra/backups/20261019-173344`.

At 2026-10-19 13:33 America/New_York, the live records contained zero owner accounts, one unused valid owner invitation, and zero responses or qualifications across campaigns. The new campaign is private v1 with zero responses. Delivered invitation counts, conversion and total costs are unknown. The class kit includes both ad versions, editable SVGs, reviewed rehearsal bundles, unsent copy/experiment criteria and a separate actual live aggregate-results snapshot. No outside acquisition experiment or qualified customer response is claimed.

Automatic approval review rejected an attempted extension of the existing owner-invitation expiry because it changes privileged-access lifetime without explicit authorization. The command was not executed; the original invitation and all account roles remain unchanged. The original invitation was subsequently consumed successfully by Ian; no extension was needed. No deployed test administrator was created.

## Deferred evidence and launch limits

### Final live rehearsal and design review — October 19 afternoon

Current deployed release is `7072324`. All 52 public-app source hashes match Git, both GitHub jobs passed, and the six HTTPS access/publication checks passed again. The prepared campaign remains private v1; real/test responses remain zero. The final live elevation-plus-karst view had zero failed/pending tiles. Current map/editor/campaign screenshots and the 20-check rehearsal record are included in Ian's refreshed offline demo kit. No redesign or new feature scope was added.

The current live core passed 20 targeted HTTPS checks: ordinary signup/sign-in/out, saves, connected private geometry, invalid-link rejection, private note create/edit, CSV attachment upload/download and anonymous isolation, account export, persistence through a new sign-in, and removal of all disposable fixtures. No server restart or deployed test administrator was needed. A separate localhost marketing rehearsal verified that the stored before/after image versions differ, the reviewed bundle matches the selected image/copy version, and export leaves the campaign unpublished. No new customer response was added.

Actual UI inspection found and reproduced one missing interaction: choosing a place point updated coordinates but showed no selected point, and existing markers could swallow the map click. The repair shows a labelled draft place point, updates it with typed/picked coordinates, hides it for blank/invalid inputs and clears it on navigation/save. Existing-marker picks now reach the drawing control. Browser verification covered selection on an existing marker, manual coordinates, save/clear, and normal marker navigation. Fourteen existing Node checks and JavaScript syntax checks pass; Python behavior is unchanged.

Design assessment from current screenshots: the public map is clean and familiar but visually generic; its six-source catalogue makes the first view feel sparse. The place editor exposes name/type/location and collapses optional fields. Studio is denser and utilitarian, with the image comparison and text materials separated. No visual redesign is recommended before the October 20 demo. Keep the map as the product's opening; the notebook headline is an alternate-offer demonstration, not a required product pivot. Use the place list when opening close-together sites at country zoom, where pins can overlap.

The later read-only handoff audit confirms **owner setup is complete**: exactly one admin account exists and the intended one-use invitation was consumed. Sign in normally with the password Ian chose. No privileged lifetime or account-role change was made by this audit. The staged live campaign remains private. Real acquisition evidence is still missing by Ian's explicit choice to defer outreach.

Outside-user trials, an actual acquisition experiment, pricing and paid demand remain unvalidated. Ian has deferred collecting real feedback for this pass; no outreach or simulated customer results are substituted. This demo demonstrates software behavior and does not satisfy the missing customer-evidence requirement by itself. The class-demo hostname remains temporary; stable hosting and verified recovery email are still required for public launch.


### Handoff, privacy and source audit — October 19 afternoon

GitHub confirms Bohdan Cherkai's `cherkaibohdan` account owns this private repository with admin access and merged PR #6 on October 5. PR #7 remains draft, open and unmerged; the branch, run instructions and account distinction are in [the handoff](33-bohdan-handoff-2026-10-19.md). No later pushed main-branch work was found; unpushed work is unknown. The handoff audit found local/remote HEAD equal and all 52 deployed app files matching Git, with successful GitHub checks.

Five isolated local privacy/publication/note checks passed again. Notes already have a required place relationship; the collection view aggregates those same notes. Publishing a place exposes its place fields and geometry, while notes/files require separate opt-in sharing. Private/pending parents remain access controlled. Photos are accepted as place attachments and served as downloads; inline preview is a genuine remaining gap, not an account failure. No new workflow or gallery is being added based on exploratory feedback.

The anonymous public catalogue contains exactly six regional markers and zero underground geometry features. Official numeric visitor-access references were found for five; the original manual pins are 1.454–5.214 km from those references. These offsets are not measured positional accuracy. No surveyed entrance was verified. Staple Bend lacks a recovered authoritative numeric trailhead reference; its marker remains approximate. Its NPS page dated October 12 says the tunnel interior is closed after rockfall while the approach trail remains open. Source records and proposed corrections are in `notes/ian/public-source-pilot/coordinate-audit.json`.

Ian approves the existing straightforward UI, zoom and map layers. LiDAR replacement, zoom changes and speculative marker redesign were withdrawn. Source gathering is now authorized in bounded batches, but new source records/files and uncertainty methods remain offline, staged and unpublished. Real acquisition remains explicitly deferred. No sensitive/private entrances, observations or user geometry are collected or overwritten.
