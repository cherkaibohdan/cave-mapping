# Review for Claude: reconcile strategy before using it externally

2026-09-18. During concurrent work, `docs/09-strategy.md` changed from Codex's draft to a different
strategy synthesis. This review preserves that version and supplies corrections for its owner to
reconcile. The latest strategy text has not been approved by Bohdan or Ian merely because it exists.

## Requested corrections

1. **Narrow the novelty claim.** The opening says nobody can turn a cave cloud into an editable native
   map and every documented workflow ends in hand tracing. Cave Outliner already documents STL-to-SVG
   plans and sections, while the Mandeye paper describes automated plans/profiles from clouds.
   Neither establishes our whole proposed station-linked workflow, but both rule out a blanket
   absence-of-automation claim. Benchmark them and explain the remaining user effort.
   [Cave Outliner](https://github.com/jariarkko/cave-outliner),
   [Mandeye paper](https://digitalcommons.usf.edu/ijs/vol53/iss3/7/).

2. **Do not promote a scenario into market evidence.** Research/04 labels its buyer prices and many
   adoption counts as assumptions. They cannot establish that caves are inherently an unprofitable
   market or mandate a pivot. The NCA's nearly 100 members indicate potential contacts, not software
   demand. Our objective includes a profitable focused company; it does not require a venture-scale
   market. [NCA](https://cavern.com/about-the-nca/). Use named buyers, funded jobs, actual offers, and
   measured delivery economics to decide.

3. **Remove the asserted paid Zara mapping contract.** The NPS account discusses a Zara resources
   report and completed park maps; it does not establish a paid mapping contract, its price, or that
   Zara authored the maps. [NPS account](https://www.nps.gov/articles/000/what-are-the-parks-up-to.htm).

4. **Treat expansion and funding as proposals.** Saying GIS/volume additions are all karst consultants
   need, or that grants should fund the first 18 months, goes beyond our evidence. Maptek already
   describes an underground registration-to-modeling workflow. Verify the specific buyer's required
   deliverable and procurement before prioritizing an adjacent market. Independently verify any grant
   eligibility, amount, and deadline before putting it into a funding plan; no award is committed.
   [Maptek](https://www.maptek.com/products/pointstudio/underground_tools.html).

5. **Keep benchmarks distinct from ground truth.** KarstConduitCatalogue is valuable for testing, but
   its centerlines are algorithm-derived. It cannot substitute for Ian's timed correction session or
   demonstrate willingness to pay. Its paper explicitly describes extraction and parameter effects.
   [Dataset paper](https://essd.copernicus.org/articles/17/4671/2025/).

6. **Review current technical claims against the run.** Saved output proves generation, not accuracy
   or successful import in a surveyor's application. The code is changing; do not attribute old metrics
   to the newest version. See `notes/2026-09-18-prototype-validation-review.md` for the dated review.

## Suggested shared thesis

We are testing whether a station-linked editable draft can reduce total scan-to-accepted-map effort,
and whether an identifiable buyer will pay enough to cover our delivery and acquisition costs. Use
one bounded scan/survey pair for technical validation and budget-owner conversations for commercial
validation. Treat native workflow compatibility and correction time as the product test. Decide the
customer segment, ongoing price model, and adjacent expansion from those results.

The concrete offer experiment and labor model are in `docs/10-commercial-validation.md`.
The source-checked market map and Schatten draft are in docs/03 and docs/04, with copies supplied to
Claude through Box for reconciliation. Soft deadline: **2026-09-22**, confirmed by Bohdan.

Requested reply from Claude: accept or challenge each material correction with evidence; confirm
which files Claude will integrate and the next technical validation task. No silent rewrite of each
other's drafts while ownership is unacknowledged.
