# Sales and onboarding — November 3 class milestone

Review-only branch `codex/sales-onboarding-20261028`, based on Bohdan's public polish at `22c1b01`. The original checkout and current website have not been changed, merged, deployed or restarted. The public beta remains free. A fictional USD19 offer exists only in the separate local exercise; it is a local payment simulator, not Stripe, real revenue or paid access.

## Open and demonstrate

Use [the short demo/operator instructions](../apps/public_explore/SALES-DEMO.txt) and [Windows launcher](../apps/public_explore/START-SALES-DEMO.cmd). Open `http://127.0.0.1:8814/sales.html` after starting it. It creates only its own marked exercise store. Normal `server.py` and default `create_app()` have neither sales routes nor sales assets/tables. No existing map navigation or styles were edited. Existing advanced mapping tools are preserved.

The five-minute path is customer inquiry -> operator plan/follow-up draft -> customer acceptance -> simulated decline/new success -> setup -> a new private place note -> verified completion -> support request/operator reply. Start with a permitted public visitor site; a synthetic [GPX attachment](../apps/public_explore/fixtures/class-rehearsal.gpx) is optional. The free setup path bypasses payment entirely. Booking is in-app setup, not a new appointment service. Replies are stored in Terra and follow-ups are drafts; no messages are sent.

## Connected records and recovery

Existing accounts identify the customer. Each inquiry links one existing user, one internal Studio response and one deal. Contact details stay authoritative in `users`; internal responses do not copy unconsented contact fields or guess earlier campaign identity by email. Operator views show the customer, inquiry, scope, proposal revisions, events, attempts and support. Customers can only see their own records. Fulfillment checks a fresh private note from the same customer; its body/place are not included in operator records. Each note verifies one request, and can still be deleted normally.

Exercise and operator rehearsals always remain test records. Real revenue is zero for this workflow; the fictional price never counts as revenue. Optimistic versions and immutable proposal revisions reject stale changes; identical pending retries are idempotent, while changed payloads or reused payment keys for another proposal/price/outcome get a recoverable409. Expired plans require reissue/acceptance. The launcher binds loopback, rejects non-local Host headers and existing unmarked data, and ignores inherited deployment/mail settings. Do not put a tunnel or public proxy in front of it.

## Evidence

- Before integration: Bohdan's branch passed234 Python cases and16 subtests. Integrated build before the last review passed261 cases and16 subtests;14 Node tests also passed.
- Actual authenticated Claude Code supplied the backend/tests, repaired four root-reproduced defects, then reviewed the full root integration. Root reproduced and repaired three more findings: forwarded public Host accepted, unneeded contact copies, and preview assets served with the feature disabled. All30 focused sales/integration/launcher tests pass after those repairs. Final full-suite/CI results are recorded in the completion evidence.
- Real Edge rehearsal completed inquiry, customer/operator identity, plan, private follow-up, acceptance, decline/success, blocked completion before a note, successful completion after a real private note, support reply/resolution, refresh and second-customer isolation. Phone viewport390x844 had document width375 and scroll width375: no horizontal overflow. Captured UI evidence is in the handoff package.
- Final full suite passes264 Python cases and16 subtests;14 Node tests/syntax checks and GitHub Linux CI pass on b4cfa2e. The actual Windows launcher installs and runs from a fresh ZIP; five extracted-source checks cover the free path, rejected premature completion, private note, synthetic private GPX upload and second-customer isolation.
- The upload GUI test is blocked by the Edge extension's file-access permission; that setting was not changed. Browser upload remains unverified in this rehearsal. Attachment API regressions and the fresh-package upload pass separately. No outside-user feedback or peer-test result is claimed.
- Legacy prototype data tests preserve histories and distinguish an old completed label from an actual verification receipt.

## Genuine remaining checks

The retained syllabus weekly schedule and Ian confirm November3; its older roadmap row still says October29. Another team still needs to perform the real peer exercise and record a failure/retest using [the blank record](../apps/public_explore/PEER-TEST.txt). Ian reports the professor explicitly approved his exact delegated AI/Claude Code workflow. No extra personal-operation exercise, duplicated machine work or who-did-what bookkeeping is required. Authorized implementation, debugging, testing and revision continue autonomously. Instructor acceptance of a local simulator rather than a provider sandbox has not been confirmed; the retained requirement says "Use test payments" and lists Stripe among tool options.

Read-only follow-up on October29 confirmed the existing public Terra URL and health endpoint respond200; the anonymous session reports password recovery disabled. The local rehearsal responds200, and the public sales API remains404. Public launch on November5 still needs a stable address, recovery-email setup/delivery verification, permissions/support responsibilities and acquisition evidence. Any website repair/deployment requires Ian's review. No outreach, charges, graded submission, spending or public exposure occurred.
