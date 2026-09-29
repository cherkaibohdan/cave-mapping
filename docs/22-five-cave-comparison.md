# Five-cave 2D comparison — 2026-09-28

Bohdan requested visible 2D conversions and scores for Ian's five uploaded caves.
Eight scan files cover those five references. The private review contains five
editable plan sheets, the eight original scan sheets with profiles/sections,
full-resolution reference/draft/overlap images, an offline gallery and machine-readable results.
Names, reference crops, geometry and source paths remain in ignored local data.

Local report: `data/processed/five-cave-review-2026-09-28/index.html`.
Local overview: `data/processed/five-cave-review-2026-09-28/contact_sheet.png`.
Local archive: `data/processed/five-cave-review-2026-09-28.zip`.

## What is scored

**Fitted footprint agreement / 100 = 100 × intersection / union (IoU).**
Reference scale is read consistently from metre ticks. Scan model units are assumed
to be metres; physical scale remains unverified. Rotation and translation are fitted
against the same reference. Scale fitting and reflection are disabled. Coarse rotation
search uses 3-degree steps with three seeds refined at 0.5 degrees; this is a fitted
diagnostic, not a guarantee of globally optimal placement.

Scoring reads the exact rings in the generated SVG, not a second sample of the scan.
The complete raster union includes outside-reference pixels once, retains disconnected
components, and preserves holes in the generated outlines. The reference silhouette,
however, fills internal symbols/holes: the score does not test obstacles or clearance.
Precision is intersection/draft area; recall is intersection/reference area. Boundary
distances are fitted, nominal-scale descriptive distances, not survey errors.

When two scans exist, each is fitted independently and their union is illustrative.
This does not establish a measured join, relative elevation or passage connectivity.
Separate level drawings are never joined according to arbitrary page position.
The vertical pit has no inferred plan-wall footprint, so only its projected scan
extent is scored. That result must not be ranked against wall-outline scores.

## Recorded results (anonymous report order)

R1–R5 follow the gallery order; dataset identity stays in the private configuration.

| Map/view | Scope | IoU /100 | Precision | Recall | Mask sensitivity /100 |
|---|---|---:|---:|---:|---:|
| R1 | One wall outline | 70.5 | 81.2% | 84.3% | 70.1–70.5 |
| R2 | Independent-fit wall union | 64.7 | 97.0% | 66.0% | 56.6–77.5 |
| R3 original | Independent fit, nested scans | 75.8 | 95.4% | 78.7% | 74.7–75.8 |
| R3 alternative | Complementary placement hypothesis | 91.1 | 95.8% | 94.9% | 90.0–91.1 |
| R4 | Projected extent only | 68.5 | 68.5% | 100.0% | 68.5–68.6 |
| R5 upper | Provisional scan-to-level assignment | 52.3 | 59.6% | 80.9% | 51.8–52.3 |
| R5 lower | Provisional scan-to-level assignment | 17.3 | 99.9% | 17.3% | 16.4–20.4 |

Mask sensitivity varies the ink gap-closing radius while holding the fitted draft
pose fixed. It is neither a confidence interval nor measured field uncertainty.
No grading threshold, average, overall safety score or pass/fail is assigned.

- R1 broadly resembles its reference, but the footprint has missing and excess areas.
- R2 is mostly inside the reference and omits about a third of its area. Its dashed/open
  reference boundaries produce material sensitivity to mask extraction.
- R3 correction: the lower passage is present in the second scan. Independent fitting
  nested that scan in the first chamber. Fitting it to still-unexplained reference area
  gives an alternative placement with 91.1 overlap. Both results are retained; Ian must
  confirm the join. This changes comparison placement, not measured geometry accuracy.
  Complementary fitting can incorrectly separate genuinely overlapping scans.
- R4 encloses the reference plan but has excess projected area and no inferred plan walls.
  The original sheet's profile/sections are essential for understanding the vertical scan.
- R5's scan-to-level pairing is unconfirmed. The upper scan includes broad exterior geometry;
  the lower draft covers only a small part of the provisionally assigned reference. Confirm
  coverage before attributing the mismatch to reconstruction performance.

Three reference headers identify scan-based drafting; two say surveying. None supplies
matched independent station/check measurements. Bohdan confirmed that these measurements
are not yet available. These outputs remain review drafts, not maps validated for navigation.

## Reference audit and corrections

The first page of each of four PDFs contains the drawings; every second page is blank.
The fifth reference is a JPEG. Plan views were distinguished from profiles and scale bars
were checked visually against metre ticks. New private configuration leaves Claude's
existing evaluation configuration unchanged.

The older comparison crop omitted R2's distal continuation; the corrected mask is 14.3%
larger before the scale-bar correction. R3's old text exclusion removed a real wall segment;
tightening the exclusion restored the chamber outline. R5 contains distinct upper/lower plans;
the former crop covered only the lower plan. These changes, fixed handedness, exact exported
geometry and full union accounting mean the new scores are not a pipeline improvement delta
relative to the older baseline. Do not compare them as if the evaluation setup were unchanged.

## Placement correction and reproduction

Claude challenged the R3 interpretation in c-020. Codex reproduced it with the exact
exported rings, unchanged scale and no reflection. The private gallery, ZIP and PDF
now show both hypotheses. The original ZIP and PDF are preserved with `-original`
suffixes. Historical generation hashes remain those of the original runs; new symbol
editing sources require fresh generation before report reuse.

`fit_complementary` in `map_agreement.py` computes the unexplained reference using
the complete placed union. The report builder accepts an explicit
`placement_method: complementary-hypothesis` view alongside the original independent
view. Store the corrected private configuration and generation fingerprints with each
new report. This option proposes a placement; it does not register scans.

## Original reproduction and verification

Generation artifacts come from the eight mesh runs under
`data/processed/accuracy-2026-09-28/released-meshes/`. All source-file hashes, four required
artifact hashes per scan, and every recorded generation-module hash were verified against
current local files before reuse. A declared failed-control state blocks report construction.
The new comparison module is recorded separately from the unchanged generation modules.

```sh
.venv/bin/python scripts/build_five_cave_report.py \
  --config data/private/maps/five-cave-report.private.json \
  --drafts data/processed/accuracy-2026-09-28/released-meshes \
  --out data/processed/five-cave-review-new
```

Install `requirements-report.txt` in addition to the core requirements if needed. The output
directory must not already exist. No scan is uploaded or copied into the report archive.

Independent code review recomputed all six scores from the copied SVGs and saved poses,
reproducing every stored metric exactly. All master-plan scored path coordinates match the
original scan sheets, and their fitted display matrices match saved poses within 1e-9.
Raster previews of all five plan sheets and the comparison overview were inspected locally.
The report contains a manifest of generated file hashes; that detects edits, not accuracy.
The complete suite passed 416 tests, including native Survex checks. Regression coverage includes complete outside unions, disconnected components, holes,
no-reflection defaults, SVG affine consistency, memory bounds, stale sources and failed controls.

Claude's evaluation files were read and audited but left under Claude's ownership. Codex's
independent scorer and report tools are separate; findings and corrected scope are in comms.
