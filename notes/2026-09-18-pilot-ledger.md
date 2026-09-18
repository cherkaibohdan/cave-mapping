# Pilot ledger — 2026-09-18

Blank workbook prepared for the bounded pilot experiment in
[docs/10](../docs/10-commercial-validation.md). No customer results, income, or measured time are prefilled.
The $900 price, $90 direct costs, $50 hourly cost, and 40% contribution target are unvalidated internal
assumptions. They imply nine total labor hours; positive contribution is not company profit.

Template: `outputs/01a0b58b-8cb9-73b1-9074-d197b582c4be/cave-pilot-ledger.xlsx` in the local repo.
Editable private copy: Box > Cave Mapping > comms > pilots > pilot-ledger.xlsx.
The local `comms/pilots` link points there and is gitignored; a fresh clone must set it up as described
in [the migration guide](../docs/12-github-migration.md). Keep actual job entries there, outside the legacy
Shared mirror and git. Use private IDs, with
contact, quote, acceptance, spend evidence, and technical records in separate private intake/job files.
The workbook covers economics and time, not the complete customer record.

## Use

1. **Pilot:** change illustrative quote inputs and estimated hours. This estimates feasibility; it does
   not overwrite historical job rates. Change the hourly input to $25 and $100 to inspect sensitivity.
2. **Jobs:** one unique private ID per job. Enter type, outcome, net revenue, cumulative cash receipts
   less refunds, direct costs, and the job's frozen hourly cost. Enter genuine zeros explicitly.
   Net revenue excludes taxes and reflects discounts/refunds. Cash and earned revenue are separate.
   Negative net cash requires a separately reviewed adjustment; do not substitute zero to silence an error.
3. **Time:** log each person's activity and actual labor hours, including allocated acquisition time.
   Timed or recorded entries can complete a job; estimates remain provisional. A true zero-hour job
   still needs an explicit zero-hour record. Missing or unknown job IDs must be resolved.
4. Close the time record only when all labor is logged. Complete accepted jobs enter the contribution
   summary. Missing costs, invalid time, duplicate IDs, or unassigned labor suppress finalized economics.
   Rejected and unpaid work must remain visible as investment/cost, not disappear from the record.
5. Enter comparable customer baseline and assisted-workflow hours with their evidence type. The
   difference is time saved, not a demonstrated cash saving. Record correction and learning effects
   in the intake evidence. Company results also require development, fixed overhead, and investment costs.

Capacity is **30 jobs (rows 9–38) and 200 time entries (rows 9–208)**. Use prepared amber input rows
only; formulas do not automatically extend. Start a new ledger when full. A guard checks input cells
in the subsequent rows through row 1000 and suppresses finalized totals when overflow is detected;
it is not a promise that arbitrary cells outside the prepared area are monitored.

## Verification

The workbook was recalculated and exported with the spreadsheet artifact engine. Behavioral checks
covered quote sensitivity, missing costs/time, zero revenue/hours, duplicate IDs, provisional estimates,
unassigned labor, orphan cash, overflow, and the last prepared rows. Temporary check data was cleared
before export. Formula-error inspection and rendered-sheet review completed. Native Excel/Numbers
behavior has not been separately verified; this is a small working ledger, not accounting software.

The blank template can be shared. Completed private copies must not be committed or used in public
examples. The sync script regenerates Shared/outputs from pipeline results, so the live copy belongs
in comms/pilots and is preserved independently of that mirror.
