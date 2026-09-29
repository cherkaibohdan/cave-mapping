# Financial model review — 2026-09-28

Reviewed original financial model at commit `9196ba3` for the 2026-09-29 class decision. Original files are preserved. The reviewed service model and decision are linked from [docs/26](../docs/26-september-29-business-decision.md).

## Material findings

1. **The original three-year model is not a service-only business case.** Its Base year 3 includes 350 subscribers and five licenses, contributing 57.6% of modeled revenue. No validated purchase frequency or subscriber/license pipeline was found. Removing these channels materially changes the result.
2. **Fixed founder work was missing.** Original economic-profit/capacity calculations omit development and administration time. They also omit subscriber acquisition/support labor and do not cleanly distinguish new from renewing license customers. The reviewed model includes fixed founder time separately from sales and delivery labor.
3. **Whole jobs matter.** At the original 3% fee assumption, eight $900 jobs leave a $36 annual cash loss against $6,300 overhead. Round break-even up to nine jobs, not to “8.0.” With the reviewed two-payment card benchmark, the eight-job cash loss is $33.60 and the threshold remains nine.
4. **Cash profit with unpaid founders is not full profitability.** At the original $900/18-hour/$90 assumptions, contribution is −$117 after $50/hour labor. The reviewed fee calculation gives −$116.70. No volume can cover fixed economic costs while unit contribution remains negative.
5. **The first positive cash year is not durable break-even.** The original Low case crosses annual cash break-even in year 2, but cumulative cash is negative again by year 3 after modeled payroll. A first-crossing label needs its scope and time horizon.
6. **Original spreadsheets did not carry cached calculation results.** All 227 formulas inspected had no cached values. The reviewed workbook is recalculated and its exported cached values are checked; unsupported/invalid inputs must not silently produce plausible output.
7. **Narrative conclusions must follow inputs.** Hardcoded stop/continue language, a $1 million revenue hurdle, and categorical claims about who cannot pay are not established decision rules. The reviewed decision uses observed acceptance, labor, payment, capacity and qualified buyer responses.

## Evidence review

The [outreach log](outreach-log.md) is empty. The private pilot ledger has no entered job/payment or time records. No independent budget owner, accepted quote, funded next job, invoice, acceptance, or repeat order was established in the inspected records. Missing records are not proof that no unrecorded conversations occurred. Founder experience and actual maps are valid workflow evidence, not independent customer validation.

External sources are linked in [docs/26](../docs/26-september-29-business-decision.md), including the published [US domestic card benchmark](https://stripe.com/us/pricing). The reviewed model assumes using that payment method and two charges per job; those operational choices are not facts about an existing business.

## Reproduction and boundaries

- Original workbook SHA-256: `d7cd9b35a9543d7186d71bb73feae5db3db9ecbb8af15876a847da7909baa07e`.
- Original builder SHA-256: `ecbfdbb4277a068508e68e7455a44f9483f513128a97b35deb21a3a0840dc1a7`.
- New builder: [scripts/build_business_model.mjs](../scripts/build_business_model.mjs).
- New workbook, sheet renders, and verification report: `outputs/01a0ea6b-b26a-7ec1-94e0-706edc8f0a50/`.
- Independent arithmetic reproduces the main unit, funnel, full-cost, whole-job and capacity results. Formula perturbations check price, time, margin, conversion and impossible break-even cases before restoring the stated base assumptions.
- Final verification: 15 recalculation cases passed, including failed outreach with zero wins, missing inputs, invalid negative delivery time, and conversion above 100%. Every exported formula has a cached result and no formula errors were found. Both tabs were visually reviewed. Native desktop Excel was not separately run.
- Final workbook SHA-256: `15a0ad96c1c1c7a4a30e084046ec5c09a3d40e2ecd0bc3c1042a411f4e784fd1`. Root independently read the saved XLSX and reproduced the main results. At zero conversion the model retains 48 prospecting hours and an annual economic loss of $32,700; the base results stay unchanged.

No new customer contacts, quotes, payments, website publication, or pipeline changes were made in this financial review. The recommendation is a bounded validation experiment and no-go on launch/scale until the evidence gates are met; it is not a definitive market rejection.
