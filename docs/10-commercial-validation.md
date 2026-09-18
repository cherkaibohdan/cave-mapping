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
