# Commercial validation: earn payment and measure the cost

2026-09-18. **Proposal for Bohdan and Ian to confirm; no pricing, customer commitment, or strategy change is decided here.** This is an experiment plan using internal evidence, not a market forecast. Research estimates of market size and willingness to pay are not purchase evidence.

## The decision we need

Can we repeatedly sell a narrowly scoped scan-to-map service for more than its full delivery and acquisition cost? Start with a manually assisted service and automate the expensive repeated steps. Do not fund broad feature development with hypothetical subscriptions.

Proposed sequence: Ian's matched scan/survey test → buyer interviews → three written pilot offers → paid delivery → repeat purchase. A successful real-cloud run alone does not establish accuracy, usefulness, payment, or margin. The technical comparison follows [the concierge plan](06-concierge-run.md), with acceptance thresholds agreed for the specific input before quoting.

## First ten conversations

Ian proposes introductions; Bohdan owns the commercial record and quotes. Contacting people requires a separate outreach instruction.

| Mix | What we need to learn |
|---|---|
| 3 karst/geotechnical consultants | Recent paid projects with accessible scanned voids, required deliverables, and who buys processing |
| 2 show-cave operators or their survey contractors | Actual map/engineering purchases and the next funded project |
| 2 agency cave-program staff | Budget owner, contracting route, and whether an external pilot can be purchased |
| 1 conservancy decision-maker | Whether paid processing has a real budget or depends entirely on volunteers |
| 2 practicing survey cartographers | Workflow, correction burden, acceptance; include Ian, but separate his evidence from independent buyers |

These are research targets, not chosen customer segments. Prefer contacts with an existing scan and a deliverable due. Keep technical users and spending authorities separate in the record.

Ask these exact questions about the most recent relevant job:

1. “Show us the final deliverable. What decision or client requirement made it necessary?”
2. “Who did each step after scanning, and how many hours did cleanup, registration, drafting, checking, and revisions take?”
3. “What did your organization actually pay for that work? Can you share a redacted invoice, purchase order, or internal job-cost record?”
4. “Which software costs would still exist if we did the processing?”
5. “How many comparable jobs did you complete in the last 12 months? How many already have funding in the coming 12 months?”
6. “Which of those hours were paid staff or contractor hours, and which were volunteer time? Would saving them reduce cost, release capacity, or just improve convenience?”
7. “Who controls this budget, what amount can they approve, and what procurement steps and payment terms apply?”
8. “What is your next specific project, required completion date, available scan, and authorized budget?”
9. “Which formats, station ties, accuracy checks, and corrections would make you accept or reject our draft?”
10. After showing a scoped offer: “Will the budget owner approve this paid pilot? What prevents approval, and what dated next step can we record?”

Record refusals and missing evidence. Compliments, introductions, hypothetical price answers, and free-test acceptance do not count as payment validation.

Label each time baseline as directly timed, recorded from an earlier job, or recalled. Record task scope
and operator experience so comparisons are interpretable; redoing a familiar passage may be faster for
reasons unrelated to our tool. Report customer correction time separately from our delivery labor.

## Draft paid-pilot offer

**Experimental quote hypothesis: $900 for one bounded job; not a market rate.** Offer only after preflight proves we can deliver within the cost cap. Change the scope or decline when it cannot.

> We will convert one existing scan covering up to 100 m of a single passage into an editable draft: centerline, plan walls, dimensions, and cross-sections at agreed locations. Deliverables are SVG, Survex `.svx`, and CSV, subject to your confirmation that these work in your actual tools. We include an overlay against your supplied survey, documented gaps and alignment residuals, and one consolidated correction round.
>
> You supply the scan, matching survey/control information, permission to process it, and one reviewer. We agree the input extent, station correspondences, measurable acceptance checks, and delivery date before work starts. Proposed payment is 50% at start and 50% on acceptance; agree the remedy for missed acceptance before invoicing. Final cartographic interpretation and sign-off remain with your surveyor.

Exclude capture, whole-network reconstruction, unbounded scan repair, additional formats, and engineering certification. Do not promise automatic registration or unsupported exports. If manual alignment is necessary, include its time in the quote. Explain limitations before purchase. Use private job IDs; keep scans and sensitive identifiers out of public examples.

Proposed discovery allowance: one internal Ian benchmark and at most one external unpaid usability test, each capped at six founder hours. Log both as investment. Any exception needs an explicit budget decision. **No automatic free tier or unlimited free pilots.**

## Economics for every job

Track all human time: preflight, cleanup, registration, pipeline operation, corrections, QA, calls, administration, sales, onboarding, and support. Include unsuccessful sales time allocated across resulting wins. Machine runtime is not human time. Count AI/tool spending and other direct costs separately.

Use a **proposed $50/hour founder shadow cost**, replaceable by an agreed rate; also calculate sensitivity at $25 and $100. Unpaid founders are not free production capacity.

```text
H = delivery + corrections + support + admin + allocated acquisition hours
C = H × hourly cost + direct compute/tool/payment/contractor costs
P = realized revenue after discounts/refunds, excluding pass-through taxes
Labor-adjusted contribution = P − C
Contribution margin = (P − C) / P
Minimum feasible price = C / (1 − target margin)
Maximum affordable hours = [P × (1 − target margin) − direct costs] / hourly cost
Operating result = sum(contributions) − fixed overhead − development cost
```

Proposed target margin: 40%. At $900, $90 direct costs, and $50/hour, the total hour allowance is **9 hours**, including allocated acquisition. These are experiment assumptions. Track reusable development separately; positive job contribution does not mean company profitability.
For unpaid tests, record the cost as investment; percentage margin is undefined at zero revenue.

Compare minimum feasible price with an actual approved budget. Quantify customer savings using avoidable paid cost or evidenced additional billable capacity, subtracting their remaining correction time. Do not price volunteer hours as cash savings.

## Continue, change, or stop

Proposed gates, reviewed after the ten interviews and again after three offers:

- Proceed to offers only for named budget owners with suitable data, a specific funded need, and agreed acceptance checks.
- Continue the same offer after two independent organizations pay, accept delivery, and each achieves at least 40% labor-adjusted contribution. Seek one repeat purchase or funded follow-on; an annual license requires evidence of frequency.
- If customers buy but margin fails, reduce scope, raise price, or automate the largest measured cost. Retest with one bounded job before broader development.
- If three qualified offers yield no paid approval, record objections and test one revised segment/offer. After three further qualified refusals, park that offer. Procurement-delayed opportunities remain pending, not wins.

Keep a private job ledger: job ID, segment, user/budget owner, evidence of prior spend, annual frequency, funded next job/date, quote/version, scope, acceptance criteria, decision/reason, cash received/date, time by activity/person, direct costs, customer baseline/correction time, technical failures, margin, and follow-on commitment. Store identifying contacts privately; report anonymized totals in project docs.

## Prepared tools — 2026-09-18

Use the [intake form](../notes/pilot-intake-template.md) for scope, controls, permissions, acceptance,
and the evidence gate. The [ledger guide](../notes/2026-09-18-pilot-ledger.md) explains the workbook
for job economics and labor; keep contact, offer, and acceptance records alongside it in private Box.
The [six-organization shortlist](../notes/2026-09-18-prospect-shortlist.md) supplies sourced interview
targets and disqualifying questions. No prospect has been contacted or qualified by this preparation.

## G3/G5 trial protocol — 2026-09-22

This implements the proposed G3 drafting-resemblance and G5 time-saving gates in
[the operating plan](14-operating-plan.md). It changes no prices or commercial commitments.
These are tests to run, not completed gates or claims about current product capabilities.

### 1. Freeze three scoped trials before measuring

Codex maintains the protocol/log; Ian confirms field provenance and recruits a cartographer;
the cartographer agrees the deliverable and judges acceptance; Claude records the assisted build.
Use private IDs T01–T03, covering three representative scopes, including one difficult input
(for example, incomplete coverage, an open chamber, or awkward branching). Record why each was
selected and every exclusion. A crop cannot silently remove the difficulty being tested.
Three trials provide an initial decision signal, not a representative market or accuracy estimate.

For each trial, complete the private intake form and freeze an acceptance sheet containing:

- Input versions, device/app if known, scale/frame evidence, permissions and overlapping coverage.
- Included passages/rooms/levels, excluded regions, known gaps and the intended use of the map.
- Required outputs, editable format, target application/version, station ties and section locations.
- Final quality checks, measurement method, numerical tolerances where needed, and reviewer/date.
- Both workflows, operators/experience, training allowance, order, timing boundaries and stop limit.
- Code/settings, baseline application versions, reference provenance and planned evidence files.

Use the same starting information and final acceptance criteria for both workflows. Record any
unavoidable difference. Finish shared preparation before either arm only if both would need it;
record and add its person-minutes to each arm's total, rather than treating preparation as free.
If inputs or criteria are missing, mark the trial not ready; do not start a purported G5 test.
After starting, scope/build changes create a dated amendment and a new attempt, preserving old logs.

### 2. Choose a fair baseline and limit practice effects

Observe the cartographer's actual workflow, then select the strongest relevant existing workflow
they can competently use for the agreed task. Consider the current workflow plus CaveWhere,
Cave Outliner, or other available tools where relevant; record the choice and why alternatives
were unsuitable. Do not force a deliberately slow tracing baseline or assume advertised features work.
Record familiarization time for both arms separately and in first-use totals; subsequent-use
results must disclose what training/setup was reused. Recalled hours are discovery evidence only.

Prefer comparable passages with similar coverage, complexity and deliverables, allocating the
workflow/order before starting. Counterbalance baseline-first and assisted-first across trials
or operators. If reusing the same passage, preserve both attempts, prevent copying a prior draft,
and record prior exposure; counterbalancing reduces but does not remove learning effects.
Report passage/operator differences and order effects; three trials cannot reliably estimate them.
If comparability is not defensible, call the time comparison not evaluable instead of a G5 pass.

### 3. Separate G3 resemblance, G4 accuracy and final quality

G3 compares the draft with the supplied map only over confirmed overlapping coverage. Document
alignment method and mark controls used to fit it; preserve the initial draft, overlay and every
requested correction. Record whether the reference is scan-derived, independently surveyed or
unknown. Agreement with a drawing measures resemblance, not independent dimensional accuracy.

G4 requires independent check stations/dimensions withheld from fitting and their uncertainty;
report those errors separately from fitted-control residuals. If absent, G4 remains unvalidated.
No residual or visual overlay automatically establishes a survey grade. G3/G5 may assess a scoped
drafting task without passing G4 only if that limitation is explicit in its agreed intended use.

Before timing, the reviewer agrees what constitutes an accepted final map. Checks include:

- Reopen, edit, save and reopen the delivered file in the actual target application/version.
- Confirm scale, orientation, station identity/ties and coverage/topology against supplied evidence.
- Check required walls, dimensions, sections and profile; identify gaps and omitted regions visibly.
- Confirm required interpretation/symbols and corrections are complete for the agreed deliverable.
- Apply pre-agreed tolerances and record unresolved defects, rejection reasons and reviewer sign-off.

Do not assume an exported file passes these checks. A draft needing further work is unfinished;
the clock includes bringing it to the same agreed final quality as the baseline. Where practical,
have a second cartographer review anonymized outputs without workflow labels; record any unblinding.

### 4. Time the entire delivered workflow

Start at the agreed input handoff and stop at accepted final delivery or the predeclared stop limit.
Record active human minutes by person/role and activity for both arms: intake/setup, obtaining or
checking controls, calibration/registration, cleanup, processing supervision, drafting, manual
correction, import/export repairs, QA, revisions, support and retries. Required case-specific code
or automation repairs count as delivery labor even if reusable later. Log general product R&D
outside the trial separately; do not retroactively relabel unsuccessful delivery work as R&D.

Keep customer/cartographer minutes, founder/concierge minutes, and their combined person-minutes.
Count concurrent people separately; never count the same person's overlapping intervals twice.
Record unattended machine runtime, elapsed wall time and waiting separately; passive compute is
not active labor. Calls count for every participant. Every failed attempt and its support remain
attached to the case; the accepted retry does not reset labor to zero. Record direct tool/compute
costs and paid/volunteer status for the existing economics ledger, without treating volunteers as free.

### 5. Predeclare the G5 decision and retain failures

For comparable, accepted baseline and assisted outputs, with a positive measured baseline:

```text
B = all baseline active person-minutes (customer + provider + shared preparation + failed attempts)
A = all assisted active person-minutes (customer + provider + shared preparation + failed attempts)
combined labor saved (%) = 100 * (B - A) / B
customer labor saved (%) = 100 * (B_customer - A_customer) / B_customer, if B_customer > 0
```

Proposed G5 pass: **at least 50% combined labor saved on each of the three comparable, accepted
trials**, including the difficult case. Report customer savings and founder delivery labor beside
that result; moving work to a concierge does not establish total time saved. Do not average away
a failing case. Use first-use totals for this G5 gate; report subsequent-use totals separately
with their setup allocation rather than selecting whichever result looks better.

An assisted result rejected or unfinished at the agreed limit is a failed trial, with elapsed work
reported and no accepted-result savings claim. An accepted result below 50% is also a G5 failure.
Missing/corrupt logs, an unaccepted baseline or incomparable scopes make the comparison not
evaluable: it does not pass and remains in the report. Record why, all labor incurred, and the
replacement attempt if any. Additional trials do not erase the original three or their outcomes.

### 6. Private records and a reproducible report

Keep completed records and artifacts in private Box/ignored storage using anonymized IDs. Suggested
time-row schema: `trial_id, attempt_id, arm, person_id, role, activity, start, stop, active_minutes,
machine_minutes, elapsed_minutes, outcome, evidence_ref, note`. Retain the underlying timestamps
and distinguish elapsed trial duration from summed task durations when activities overlap.

Each trial manifest links private input/output hashes, scope/acceptance versions, reference and
control provenance, build revision plus dirty diff, exact commands/settings, application versions,
machine, operator/order, preparation allocation, timing log, correction list and acceptance record.
The comparison report includes all attempts, exclusions, failures, G3 observations, separate G4
status, both labor totals, costs, practice/comparability limitations and gate outcome. Link the
economic job ledger; commercial G6/payment is separate. Commit only anonymized summaries without
raw scans, coordinates, cave names, identifying paths or private file links. Preserve originals
so a second reviewer can reconstruct every total and understand why any case failed or was excluded.
