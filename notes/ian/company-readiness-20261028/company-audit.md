# Terra company stocktake: milestones, evidence and gaps

> Raw Claude Code critique retained for traceability. Root independently checked it and corrected several overstatements, including frontier evidence, existing operator instructions, unknown hosting and the source-collector distinction. Use [the verified readiness note](../../../docs/35-company-readiness-2026-10-28.md) as the current synthesis.

> October29 clarification: Ian reports explicit professor approval of his exact delegated AI/Claude Code workflow. Historical passages below demanding personal Claude Code operation or additional who-did-what records are superseded, not current tasks or blockers. No duplicate participation exercise or attribution bookkeeping is required. The public app/health were also subsequently verified reachable; recovery is disabled. Website changes still require review.

Claude Code, 2026-10-29. Read-only review of the isolated snapshot. No source edits, no tests run, no contact with
anyone. This covers the **company** project only; the individual portfolio and other course assignments are excluded.

**How to read this:**
- "Not found" means not found in the records reviewed here. It is **not** proof that no activity happened.
- Software, plans, human activity and results are kept separate throughout.
- The financial model (`docs/26`) covers the **old assisted LiDAR mapping service**, not the current free exploration
  beta. Nothing here infers a price, demand, a paid customer or a profitable model for the beta.
- The 645k catalog count (`docs/34-open-underground-sources.md:68`) and the old test counts are as reported by their
  sources. I did not re-verify them.
- Whether any website is currently live is **unknown**.

Syllabus references are `retained-syllabus.txt:line`. Milestones are required demonstrations, not separate grades
(`:82`, `:129`); everything final is due December 3 (`:63`, `:127`).

## 1. Bottom line

The software is ahead of the business. Every milestone that asks for **human or customer evidence** is open:
- eight conversations (`:97`)
- three outside-user tests (`:106`)
- an acquisition experiment with qualified responses (`:109`)
- another team testing the sales journey (`:112`, `:302`)
- real customers after launch (`:115`)

`notes/outreach-log.md` is blank. The project also carries **three different offers** (assisted mapping service,
platform subscription hypotheses, free exploration beta) and **two public websites**. That has to be resolved before
the November 5 launch and the December 3 economics defence.

## 2. Already due (Sept 10 – Oct 20)

| Milestone | Required evidence (syllabus) | Concrete artifact found | Gap / unknown | Smallest useful next step |
|---|---|---|---|---|
| **Sept 10: foundation** (`:94`, `:163`) | Team, three opportunities, shared code/instructions/records, **market-evidence importer**, start of financial assumptions, where each record type lives | Private GitHub repo plus `comms/` protocol (`docs/05`, `docs/12`); `CLAUDE.md`; `research/01-06` (~300 sources); `docs/09-strategy.md`; `docs/01-open-questions.md` | **No market-evidence importer found.** The closest thing is the Oct 19 source-yield staging tool (`notes/ian/data-yield-20261019/REPORT.md`). Records map is informal (see §5). | Name the source-yield tool as the evidence importer **with its real date**, and adopt the records map in §5. Don't backdate. |
| **Sept 17: market intelligence** (`:97`, `:182-183`) | Sourced customer/competitor/price/offer comparison; **8 substantive conversations, half outside the close circle**; provisional name; **team agreement** (`:89`: roles, spending, ownership, account access, communication, departures); supplier timing | `docs/03-market-map.md`, `notes/2026-09-18-source-checked-market-map.md`, `notes/2026-09-18-prospect-shortlist.md`, `docs/02-discovery-interviews.md` (script); name Terra chosen **2026-09-23** (`docs/17`) | **0 conversations recorded** (`notes/outreach-log.md` empty; `docs/26:23`). **No team agreement document found.** The name came 6 days late (minor). | Humans hold and log conversations (§7). The machine can draft the team agreement for the founders to edit and sign. |
| **Sept 29: financial model + go/no-go** (`:100`, `:212`) | Pricing, demand, acquisition, production, labor, AI costs, margins, cash, break-even; verified formulas; labelled assumptions; **customer evidence and a live demand test**; **frontier experiment with baseline and success criteria** | `outputs/01a0ea6b…/Terra-Business-Model-2026-09-29.xlsx` with `business-model-verification.json` / `independent-check.json`; `docs/26` decision (**NO-GO for launch; bounded validation**); deck and speaker notes | The model is for the **mapping service only**, with **no AI/subscription cost line** separated from the $1,800 software allowance. No live demand test. **No frontier experiment was defined in the records.** Whether it was presented in class is unknown. The docs/26 validation window (Sep 29–Oct 13) has no logged result. | Write a beta cost and offer note (§6, item 2). Define the frontier experiment now, with its real date (§6, item 3). |
| **Oct 1: prototype** (`:103`, `:224`) | Early working customer task, saved records, completion tests, delivery workflow, next uncertainties | LiDAR Lead Review prototype, 2026-09-30 (`README.md:42`, `docs/30`); public app (`apps/public_explore`, Oct 8-9) | Software evidence is adequate. The prototype serves a **different product** (lead review) from today's beta. | None needed; reference it in the Dec 3 history. |
| **Oct 15: tested offering** (`:106`, `:256-257`) | Complete task; **3 intended users outside the team**; substantive revision; verified failure/repair; repeatable test; initial frontier results | Many reproduced repairs with regression tests (`docs/32:29`, `:52`, `:95`); CI; deployed rehearsals | **No outside-user tests** (`docs/32:13`; TODO:36 says Ian deferred them). Automated tests don't count. No frontier results labelled as such. `docs/31`'s held-out model comparison could qualify, but its labels are mapped sinkholes, not caves, and it doesn't report cost or human intervention. | Humans run 3 short sessions on the beta core task. The machine can prepare a one-page test script and a record sheet. |
| **Oct 20: marketing system** (`:109`, `:264-265`) | Segment/offer/brand connected to landing pages, ads, images/video, sales materials, follow-up; review, changed offer, publish/export, tracking; **acquisition experiment and qualified responses** | Studio campaigns: versioned review, image ad, PNG/bundle export, real/test split (`marketing.py`, `creative.py`, `acquisition.py`, `docs/32:46-85`) | The experiment is **staged, not run** (`docs/32:70`, `:83`): 0 real responses, and delivered invitations unknown. No video (`docs/32:73`). | Ian chooses and sends one real channel, e.g. the planned 10 invitations, then records the results in the existing `results.json` flow. |

## 3. Upcoming (Nov 3 – Nov 17)

| Milestone | Required evidence | Artifact | Gap / unknown | Smallest next step |
|---|---|---|---|---|
| **Nov 3: sales + onboarding** (`:112`, `:301-302`; Ian confirmed Nov 3 over the roadmap's Oct 29) | Inquiry → records → proposal → follow-up → booking/payment → fulfilment; **another team tests** the customer journey **and operator instructions**, including support and a failed step; test payments; repair and retest; **launch-readiness checks** | Isolated, default-off sales module and UI (`sales.py`, `sales_static/`, `run_sales_demo.py`); root reports 30 tests and an Edge rehearsal of the full journey, including decline/retry, the blocked completion and support | **No other-team test yet.** I didn't find a written **operator-instructions** document in this snapshot. The planned `docs/34-sales-onboarding-…` name also collides with the existing `docs/34-open-underground-sources.md`. "Test payments" here means a local simulator, not provider test mode; if the instructor expects Stripe test mode, Ian should confirm that in advance. Launch-readiness checks not done. The preview isn't merged or deployed, which is correct pending Ian's review. | The machine writes the operator instructions and a peer-tester script. Ian arranges one other team and runs `run_sales_demo.py` on loopback. Record the failed step they hit, repair it, retest. |
| **Nov 5: public launch** (`:115`, `:316-317`) | Accessible offer, **active acquisition channel**, working sales/delivery/support/measurement, peer-test repairs, Nov 17 targets | App core; temporary tunnel URL (`START_HERE.md:7`, `README.md:3`) | **No stable host or domain, no verified recovery email** (`TODO.md:38`, `:41`, `:44`). The VPS demo services were observed inactive, so the current URL's availability is unknown. Two websites with different messages (website proposal 2). No support path visible in the app (website proposal 3). The pre-launch obligations in `:89` (customer data, asset permissions, payment/refund, ongoing obligations) are not written down. No operating targets. | Humans choose the host and domain and set up SMTP; the machine deploys only after approval. The machine drafts a one-page launch obligations note (free beta, no payments or refunds, data deletion, support response) for Ian to sign off. |
| **Nov 10: operations** (`:118`, `:322-323`) | Automated recurring work, operating dashboard (activity, revenue, costs, exceptions), simulations labelled | Studio summary (real/test responses), sales `real_revenue_cents=0` | No cost record and no dashboard. | Build only after real costs exist (§6, item 2). |
| **Nov 17: management** (`:121`, `:345-346`) | Operating records feeding forecasts and a recurring report; one consequential change assessed; frontier update | `docs/26` workbook (mapping service) | The forecast describes the wrong product. Depends on Nov 5 activity. | Re-base the model on the beta's real costs and adoption once the cost note exists. |

## 4. Final (Dec 3; Dec 1 rehearsal)

Required (`:63`, `:127`, `:364-366`):
- a written package and **live links**
- financial results
- campaign and frontier evidence
- failures and repairs
- contributions and customer obligations
- one challenged assumption and the response to it
- the continue/pivot/close decision
- in class: run an **unfamiliar customer request** live, defend the economics, and **each student explains their
  contributions and makes a live modification** (`:85`, `:127`)
- distinguish inquiries, pilots, orders, revenue and fulfilled sales (`:129`)
- fabrication of contacts, results or revenue violates the Honor System (`:132`)

| Component | Strong existing material | Main gap |
|---|---|---|
| Failures and repairs | Plenty, well documented (`docs/21-32`, the sales round 1–3 regressions) | Needs one curated list. |
| Challenged assumption | `docs/26` (the $900 job loses money); `REPORT.md` (data yield and decline) | Pick one and show the response. |
| Economics | `docs/26` (service) | Nothing for the launched beta. |
| Campaign / frontier | Campaign workflow; `docs/31`; the yield pilot | No acquisition results; frontier experiment not formally defined. |
| Live links | — | Depend on stable hosting. |
| Individual contribution | Records show Claude Code and Codex agents building | **Whether each founder personally built, tested and modified code isn't established in these records.** Each founder must do and keep evidence of their own work; agents can't. |

## 5. Records-authority map (syllabus `:83`)

| Record | Authoritative today | Problem |
|---|---|---|
| Research | `research/`, `notes/ian/*/REPORT.md` | Fine. |
| Specs / decisions | `docs/`, `comms/decisions.md`, `apps/public_explore/README.md` | `docs/34` number collision is pending. |
| Prices / offer | **None for the beta.** Free beta (marketing `DISCLOSURE`); fictional $19 only in `sales.py` demo mode; $900 in `docs/26` (service) | Three offers, no single statement. |
| Campaigns / responses | App SQLite (`campaigns`, `leads`) on the deployed store | Live store availability is unknown. |
| Customers | App `users` table (sales operator view reads it) | Fine for the app. |
| Conversations / feedback | **Split across three places:** `notes/outreach-log.md` (blank), app `leads`, and the private Box pilot ledger (`docs/26:28`) | Choose one. I recommend `leads` for in-app feedback and `outreach-log.md` for human conversations, with a link between them. |
| Orders | Sales preview only (all test) | No real orders; correct. |
| Costs | **None.** `docs/26:56` has assumptions with "no supporting invoices" | The syllabus requires tracking subscriptions, API and operating costs (`:86`). |
| Tasks / status | `TODO.md`, `README.md`, `START_HERE.md` | **Stale.** The top Bohdan items date from Sep 18–29, and the entry links point to a temporary tunnel. |

## 6. Highest-value recovery actions (most valuable first)

1. **Human evidence sprint. Humans only; this is the largest grade and Honor-System risk.** Ian and Bohdan:
   - hold and log the remaining conversations (8 required by Sept 17, half outside the close circle);
   - run 3 outside-user sessions of the beta;
   - get one other team through the sales preview;
   - send one real acquisition channel.

   Machines can supply the scripts, record sheets and the peer-test kit, but cannot stand in for any of it.
2. **One-page "current offer and economics" note.** The machine drafts it; founders fill in the numbers.
   - It states the free beta offer and that the fictional $19 is a class simulator.
   - It says plainly that `docs/26` is the parked service model and that `docs/28` subscription tiers are unvalidated
     hypotheses.
   - It lists **actual** running costs as editable rows: subscriptions, VPS, domain, Cloudflare, API. Values come
     from receipts the founders supply; unsupplied rows stay blank, not zero.

   This removes a demonstrated bottleneck: Nov 10 and 17 and the Dec 3 defence all need it, and TODO items `:74` and
   `:87` already ask for it.
3. **Frontier experiment, defined honestly now.** The source-yield pilot already measures an uncertain AI capability
   against a baseline. Claude Code drafted extraction and root re-verified it, with measured exclusions: summary rows
   dropped, licensing corrected, an Overpass count contradicted (`REPORT.md:55`, `:65`). The machine can write criteria
   (precision of accepted records, human corrections per batch, cost/time) and apply them to the next batch, dated
   2026-10-29, not backdated.
4. **Launch-readiness pack for Nov 3/5.** The machine drafts:
   - operator instructions
   - the peer-test script
   - the launch obligations note (data handling, deletion procedure, no payments or refunds, support channel and
     response time, asset/source permissions)
   - a refresh of `TODO.md`, `README.md` and `START_HERE.md`

   Ian approves; root applies.
5. **Stable hosting decision. Human decision, then machine deployment.** Choose the host and domain and set up SMTP
   (`TODO.md:38-44`). Until then the Nov 5 "accessible offer" can't be shown reliably.

## 7. What machines can finish now vs what only humans can do

**Machines can do now** (drafts for approval):
- the offer/economics note with blank cost rows
- the frontier-experiment definition and next-batch measurement
- operator instructions, the peer-test and user-test scripts and record sheets
- the launch obligations draft
- the team-agreement draft
- refreshed TODO/README/START_HERE
- a curated failures/repairs list for Dec 3
- the website proposals (separate file)

**Only humans can do:**
- customer conversations and outside-user tests
- another team's peer test
- sending invitations or publishing a campaign
- supplying real costs and receipts
- buying a domain or hosting and creating accounts (SMTP, analytics, Mailchimp)
- approving and merging any website change
- signing the team agreement
- presenting
- each founder's own Claude Code build, explanation and live modification
- the continue/pivot/close decision

## 8. Principal risks

1. **Customer-evidence gap across five milestones.** Human-evidence requirements are unmet from Sept 17 onward.
   Fabrication would breach `:132`; the remedy is real, small and logged activity.
2. **Offer incoherence.** The service model, the platform vision on the static site and the free exploration app
   conflict, so economics and acquisition can't be defended as one company on Dec 3.
3. **Launch infrastructure.** With 7 days to Nov 5 there is no stable host, no recovery email, the current URL's
   availability is unknown, and the launch code isn't merged (PR #7 draft; `main` dated Oct 5; the sales preview is
   isolated).
4. **Two data philosophies.** The Oct 19 yield pilot is conservative: 64 reviewed candidates, nothing published. The
   Oct 20 "Founder decision" (unattributed) mass-imports 645k open records, including abandoned-mine shafts with
   uneven positional accuracy, and the catalog layer is **on by default** (`static/index.html:85`). The detail view
   warns (`catalog.js:493`), but the list does not. Whether the catalog is deployed is unknown.
5. **Individual-contribution evidence.** Agent-built work is well recorded, but the founders' own hands-on
   contributions are not. Dec 3 requires each founder to explain their work and make a live modification.
6. **Stale entry records.** Old TODO items and temporary links make the shared records look abandoned to a reviewer.
