# 30 — LiDAR Lead Review prototype (2026-09-30)

Built on branch `ian-lidar-lead-review` for the BUS 3221 checkpoint on 2026-10-01. The tool and its
own documentation live in `apps/lead_review/` (see `apps/lead_review/README.md`); this note records
the decision, the evidence and what remains unvalidated.

## Why this, tonight

Ryan, an experienced Texas caver, described his current unaided workflow: scroll manually through
USGS 3DEP LiDAR terrain over large properties looking for sinkhole-like depressions, and drop the
promising ones as pins in Gaia GPS. He asked specifically for software that finds candidate
depressions, shows him one at a time, and lets him approve or reject them.

That is a narrower and more testable product than the Terra explorer platform in docs/27: one
customer, one task, one measurable outcome (time to a field-check list), and an output format he
already uses. It is also the first piece of Terra work where a named customer stated the workflow
himself rather than us inferring it.

## What was built

A local, private, single-operator web tool:

property boundary (drawn or imported) → USGS 3DEP bare-earth elevation → closed-depression
detection → candidate pins ranked by a published score → one-at-a-time review with reject /
priority 1–5 / notes / photo → persisted decisions → ranked accepted list → GPX for Gaia.

Deliberately **not** built tonight: accounts, social features, a community cave database, a
neural-network predictor, a mobile app, or a marketing site.

## Decisions

1. **Least disruptive architecture.** The repository had no web application, only the static
   marketing site and the `src/cavemap` pipeline. The detection library was added as
   `src/cavemap/leads/` so it is importable and covered by the existing pytest configuration; the
   server and UI live in a new `apps/lead_review/`. No existing module was modified.
2. **Standard library server, vendored Leaflet, SQLite.** No framework, no build step, no CDN at
   run time, no new service. Consistent with the project's standing preference for simple tooling.
3. **Transparent detector, not a model.** Hydrological sink fill, connected components, explicit
   filters, and a four-part weighted score whose parts are displayed for every candidate. There is
   no labelled outcome data to fit a model to, and pretending otherwise would be dishonest.
4. **Algorithm score is never called cave probability.** It is a ranking, separated from the human
   priority in the schema, the UI, the GPX and the GeoJSON. Ryan's priorities are the labels a
   future model would need; the tool is built to collect them.
5. **Private by default.** Boundaries, coordinates, notes and photos are written only to
   `data/private/lead-review/`, which is git-ignored. The server binds to 127.0.0.1. The bundled
   demo uses one arbitrary public 3DEP tile with no cave and no customer property, labelled DEMO
   in the interface.
6. **Offline fallback.** Every downloaded elevation grid is cached, and the app renders its own
   hillshade from the cache, so a demo does not depend on 3DEP being reachable at the moment.

## Evidence

Measured on 2026-09-30 on this machine.

* **Live USGS 3DEP works with no API key.** A 6.04 km² property returned an 888 × 931 float32
  elevation grid at 3 m cells in about 15 s, relief 92.4 m, and produced 30 candidates.
* **Detection cost.** About 1.4 s for a 861 × 900 grid (~775k cells) after download.
* **End-to-end workflow check, live 3DEP:** 18/18 checks passed
  (`scripts/lead_review_workflow_check.py`), covering all ten course completion steps.
* **Same check on the bundled demo DEM with no network calls:** 17/17 passed in 2.8 s.
* **Automated tests:** 24 new tests pass (persistence across restart, review semantics, detector
  behaviour on planted pits, GPX/GeoJSON exchange, API workflow, 3DEP-outage fallback). Full repo
  suite on this machine: 622 passed, 1 pre-existing unrelated failure
  (`test_outline_evidence.py`), 4 modules uncollectable on Windows because `src/cavemap/draft.py`
  imports the Unix-only `resource` module.
* **UI exercised in real Chrome** (Playwright driving the actual app): demo load, keyboard review
  of candidates, notes, image upload, list sorting and filtering, map zoom to a pin, boundary
  drawing, live detection on the drawn parcel, GPX download, and reload-persistence. Two real
  defects were found this way and fixed: USGS hillshade tiles were blocked by a `crossOrigin`
  request the service does not support, and keyboard shortcuts stopped working after any checkbox
  click.

## What is not validated

* **No candidate has been checked on the ground.** Hit rate and miss rate are unknown. Nothing in
  this tool claims a cave exists.
* **No customer time saving is measured.** The claim that this is faster than Ryan's manual scroll
  is a hypothesis until he runs a session and reports his own numbers.
* **Score weights are judgement.** They have never been fitted or tested against confirmed
  entrances.
* **Entrances without a closed depression are invisible to the method** — cliff, bluff and sidehill
  entrances in particular.

## Next

Get Ryan's ranch boundary and his existing Gaia GPX. Run one real property. Record: candidates
generated, how long the review took, how many he accepted, and — after he walks them — how many
were real. That single session converts every assumption above into data, and the accept/reject
column is the first piece of proprietary outcome data the project would own.
