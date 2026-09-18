# Plan for Prof. Schatten — DRAFT, not sent

2026-09-18. Source-checked revision integrated after the c-005 file-ownership agreement. Business hypotheses remain unconfirmed.

Soft deadline for this plan: **2026-09-22, America/New_York**, confirmed by Bohdan. Commercial
terms and direction below are proposals.

## Who we would sell to first

Start with Ian as technical reviewer and recruit independent surveyors with scans and matching
surveys. Interview karst consultants, show-cave operators/contractors, and agency budget owners
about recent paid work. Our first buyer should have a funded mapping job, suitable data, and
purchase authority. We have not validated current spend or recruited external testers yet.

Free cave software is established: [Survex](https://survex.com/) processes surveys and
[Therion](https://therion.speleo.sk/) generates maps. Geometry extraction exists in
[Cave Outliner](https://github.com/jariarkko/cave-outliner) and
[Maptek](https://www.maptek.com/products/pointstudio/underground_tools.html). Our hypothesis is
that integrating a draft with the surveyor's existing work saves enough processing and correction
time to justify payment. Interviews will establish actual tools and workflows.

## Work we propose to remove

Convert one bounded passage scan into a reviewable centerline, plan-wall draft, dimensions, and
cross-sections. Initial-review exports were Survex `.svx`, editable SVG, and CSV. Confirm these
work in the reviewer's tools before accepting a job. The surveyor retains interpretation,
symbols, naming, correction, and final sign-off.

The initial saved synthetic benchmark reported **0.314 m mean centerline distance, 9.48% width
error, and 10.66% height error**; those are historical results, not results from the latest code.
The recorded real-cloud comparison reports **1.095 m mean and 2.376 m p95 agreement** with the
dataset authors' algorithmic reference (`data/processed/raufarholshellir/comparison.json`, revision
`b9993d2` with uncommitted code changes). Its 336 m output exceeds the reference's 301 m extent,
so the +11.7% length difference also mixes coverage and geometry. This is a consistency check,
not independent survey truth. Matched-survey accuracy and customer time savings remain unvalidated.
Registration exists as a module, but the [independent review](../notes/2026-09-18-registration-review.md)
found degenerate-control and survey-import failures requiring fixes. Integration with existing station
identities, branch coverage, incomplete scans, area reliability, and native import remain acceptance
checks. Freeze the code revision and parameters for each trial.

## How we would test trust and time saved

Ian supplies one scan/survey pair, control correspondences, provenance, and permission to process
privately. Limit the first experiment to one suitable passage. Align using identified
correspondences and report residuals; reserve independent checks where possible. Compare matched
dimensions and passage coverage, inspect a wall overlay, and log every correction. A geometric
centerline need not coincide with a survey traverse, so nearest-line distance alone cannot certify
survey accuracy. Agree measurement definitions and acceptance limits before the run.

Time cleanup, alignment, extraction, editing, review, and support separately. Compare the reviewer's
complete workflow with completing our draft on comparable material; label recalled timings as
estimates and account for learning from repeated work. Report customer time saved **after
corrections**, alongside all founder hours and failures. Machine runtime is not labor saved.
Hardware development stays parked.

## Price, testers, and the semester result

Test a manually assisted service before subscription software. The
[commercial-validation proposal](10-commercial-validation.md) proposes **$900** for up
to 100 m of one passage and one correction round. This is an unvalidated quote hypothesis, not a
market price or sent offer. Its proposed 40% labor-adjusted contribution target allows nine total
founder hours at an assumed $50/hour and $90 direct costs; acquisition and support must fit too.
Positive contribution alone is not company profit.

Ian is the proposed first tester; external participation depends on introductions. Proposed semester
evidence: an accepted matched-data comparison, two independent organizations paying and accepting
pilots meeting the contribution target, and one repeat purchase or funded follow-on. If users like
it but no budget owner buys, revise the offer.

Ian's matched pair and walkthrough are immediate dependencies. Deliver an evidence-backed proposal
by **2026-09-22** even if data or interviews remain pending; identify the gaps. Semester outcomes
are targets, not promises for that date.
