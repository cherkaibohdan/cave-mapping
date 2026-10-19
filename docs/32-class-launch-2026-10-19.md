# Class launch checkpoint — 2026-10-19

The public explorer app is in `apps/public_explore/`. The private LiDAR, scan and survey tools remain separate. Current work is on `codex/class-launch-20261019`, based on the October 9 public app; `main` and Bohdan's most recent GitHub changes are October 5. No later pushed work was found after fetching every remote branch. Unpushed work on another computer is unknown.

## Course requirements

Source: the final BUS 3221 Managing AI syllabus supplied in Ian's school workspace, extracted at `C:/Users/Admin/Documents/Codex/2026-10-18/can-you-give-me-a-prompt/work/syllabi/BUS_3221_Managing_AI_Fall_2026_Final.txt`, lines 58–109 and 230–245. Canvas announcements have not been checked for changes.

| Date | Requirement | Evidence now |
|---|---|---|
| October 15 | Complete working task, three intended users outside the team, revision, verified failure/repair, repeatable test, initial frontier results | Working software and reproduced repairs; no three outside-user tests found in the reviewed records. Automated tests are not customer tests. |
| October 20 | Repeatable marketing/advertising workflow; review, changed offer, publish/export, tracking, acquisition experiment and qualified responses | Campaign system implemented and tested; actual outreach and qualified customer responses remain unverified. |
| October 29 | Peer-tested sales/onboarding, customer/operator journeys, support, failure recovery, test payment | Accounts and free-beta intake implemented; peer test and payment workflow remain outstanding. |
| November 5 | Public offer, acquisition, sales, delivery, support and measurement | Temporary HTTPS class demo deployed and tested; stable production domain and mail configuration remain outstanding. |
| November 10 | Connected operations/support reporting and recovery | Basic campaign, inquiry and feedback records exist. No revenue or fulfilled sales claimed. |
| November 17 | Management reporting, consequential change, frontier results | Outstanding. Existing LiDAR ranking experiments are recorded separately in docs/31; these are not confirmed-cave accuracy. |
| December 1 / 3 | Complete draft / final package and live defense | Each student must personally use Claude Code and explain their contribution; delegated development alone does not establish this. |

The Roose investment presentation is separately due October 20. The company project is 40% of the course; milestones remain required demonstrations, with the final package due before class December 3.

## What changed

- Actual Claude Code on the authorized VPS implemented the isolated campaign module and UI. Codex integrated it and independently ran the tests. The local Claude installation's sign-in was expired; the existing VPS sign-in worked. No credentials were copied between them.
- Campaigns have editable briefs, version checks, frozen reviewed public snapshots, history and export. A changed draft leaves the prior public page intact until reviewed again. Copy uses explicit templates, not a purported runtime AI model.
- Public feedback/inquiries enter the same private operator records. Qualification is an operator assessment, not a sale. Test submissions are separate from real responses; page requests are not unique users. No emails, ads, customer contacts, orders or revenue have been fabricated.
- One-time, email-bound owner invitations let the intended owner choose a password without server commands. Secrets are hashed, expire, and can be consumed once. Generated links use fragments, not HTTP query strings.
- Five reproduced defects were repaired: unseen revisions could be published; deleting a public place could erase another person's private notes/files; removed seed places reappeared on restart; notes had no edit workflow; password changes did not revoke old recovery links.
- Public removal now archives records while retaining personal journal/files. The creator can still edit their notes with stale-write protection. A withdrawn place's changed private name/geometry is not disclosed through retained records.

## Verification

67 focused tests passed together on Windows Python 3.12 and the Linux VPS (Python 3.14), including the campaign end-to-end workflow, concurrency, privacy, schema migration, backup/restore, file restrictions and password recovery. GitHub's Linux test job also passed for the release. All public JavaScript files passed syntax checks. The installed Starlette TestClient emits an httpx deprecation warning; tests pass.

The real HTTPS browser verified login and private note editing/reload. Deployed API checks verified upload/download, two entrance points and a passage, saved places, anonymous isolation, and data surviving a service restart. Those disposable ordinary-user fixtures were then removed. Campaign revision from v1 to v2, preserving v1 until review, publishing v2, feedback intake and qualification were tested in a separate localhost browser/database. Its one test response stayed separate from zero real responses. A temporary deployed administrator was rejected by automatic approval review because privileged access was not specifically authorized; the local fixture was the safer alternative. The real owner invitation remains unused for Ian to choose a password.

An actual VPS data snapshot was restored into an isolated directory and passed SQLite integrity, health and public-campaign checks: six sites, one campaign, zero users, responses and uploaded files after fixture cleanup. Separate automated restore tests include an attachment. This is measured recovery evidence, not proof of handling unobserved customer data or traffic.

Final map QA found an actual intermittent USGS failure (six dynamic tiles failed; a later request for one returned 200). The repair uses the [official cached USGS terrain service](https://basemap.nationalmap.gov/arcgis/rest/services/USGSShadedReliefOnly/MapServer) for wider views, retains detailed 3DEP at closer zooms, retries transient failures twice, cancels stale work and offers a source-specific Retry control. Four Node regression checks pass; the repaired real browser view had zero failed/pending tiles. Cached relief uses GMTED2010 at small scales, correctly attributed. This improves request handling; it does not verify LiDAR coverage, underground geometry or navigation.

Current [HTTPS map](https://runner-instrument-mean-reported.trycloudflare.com/) and [beta feedback page](https://runner-instrument-mean-reported.trycloudflare.com/join.html?campaign=terra-beta). [Draft PR #7](https://github.com/cherkaibohdan/cave-mapping/pull/7) preserves the separate branch for review; no shared history was rewritten. The clone now fetches every remote branch, correcting the old single-branch visibility problem.

The VPS is reachable and has an active Claude Code subscription. The SSH user has no unattended root access, so this class-demo setup uses a loopback backend and a separate Cloudflare Quick Tunnel process. No existing trading/JARVIS service is modified. The official Cloudflare binary's published SHA-256 was verified. A temporary tunnel is for testing, has no uptime guarantee and changes hostname on restart: [provider limits](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/). A stable hostname is still needed for launch.

## Human evidence still needed

Share the reviewed beta link with three intended users outside the team, have them complete the actual account/save/private-place/note/file workflow, and record what failed. The form records responses; it does not prove a user finished every step or that any customer will pay. Use actual feedback for a substantive revision. Pricing, paid checkout and demand remain unvalidated.
