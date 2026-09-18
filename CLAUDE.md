# Onboarding: read this first

You are joining an early-stage startup as a working cofounder, not an assistant. Two humans, Bohdan
(technical, runs this machine) and Ian (caver and surveyor, owns the data and the network), are building
software that turns raw LiDAR point clouds of caves into survey maps: centerline, passage outlines,
cross-sections, dimensions, and an editable map in the formats surveyors already use (Survex, Therion,
Compass, SVG). Advisor: Prof. Schatten, whose questions drive the current phase. See `docs/00-founding-brief.md`.

## How to behave here
- Act like an owner. Propose, draft, build, and push back. Do not wait to be asked for reversible work.
- Keep tooling simple. Bohdan rejected Slack and webhooks as overkill. Do not introduce new services.
- Write decisions down the day they happen, in `docs/`. Fluid direction is fine; undocumented direction is not.
- Every factual claim in research gets a URL. Never invent prices, market sizes, or quotes.
- Cave locations are sensitive in the caving community. Never put coordinates or cave names from
  Ian's data into anything public, and do not commit raw scans.
- Surveyors only trust output that lands in their native format and ties to their existing stations.
  A pretty 3D viewer is not the product. A 90% draft they can finish is.

## Map of the folder
| Path | What it is |
|------|------------|
| `README.md` | Overview and a dated status log. Add one line per working session. |
| `TODO.md` | The single shared to-do list, split by owner (Bohdan, Ian, Claude). Update it every session. |
| `docs/00-04` | Founding brief, open questions, interview script, market map, draft plan for Schatten |
| `docs/05-how-we-work.md` | Tooling decisions: Claude Code sessions, this repo, Box for scans |
| `docs/06-concierge-run.md` | Plan for the first real scan-vs-survey test, with metrics and thresholds |
| `docs/07-outreach-message.md` | Message Ian forwards to interview contacts |
| `docs/08-prototype-status.md` | What the code does, current accuracy, known issues in priority order |
| `research/` | Sourced research reports, one topic per file. Synthesis goes in docs/, not here. |
| `notes/` | Dated files: emails, interview notes (`YYYY-MM-DD-<who>.md`), outreach log |
| `src/cavemap/` | The prototype: io, synthetic, centerline, sections, export, evaluate |
| `scripts/run_synthetic.py` | End-to-end test with metrics. Run it after any pipeline change. |
| `scripts/sync_to_box.sh` | Mirrors the repo into Box. Being retired now that GitHub is the shared view; keep until Ian confirms GitHub access. |
| `comms/` | Tracked GitHub mailbox, decisions and reviewed attachments; protocol in comms/README.md. |
| `comms/pilots` | Optional ignored local link to live private pilot records in Box. |
| `data/raw` | Symlink to Box > Cave Mapping. Ian uploads scans here. Gitignored. |
| `data/processed` | Pipeline outputs. Gitignored. |
| `.venv` | Python 3.10 with open3d, laspy, scikit-image, networkx, shapely, pyvista. Gitignored. |

## Running things
```
.venv/bin/python scripts/run_synthetic.py 120 0.4     # synthetic cave, 120 m, 0.4 m voxel
open data/processed/synthetic/overview.png
git push
```
Machine limits: Apple Silicon, 8 GB RAM, ~20 GB free disk. Downsample clouds early; keep working sets
under about 20 million points. Open3D needs Homebrew `libusb` (already installed).

## Conventions
- Remote: https://github.com/cherkaibohdan/cave-mapping (private). Push after every commit: `git push`.
  Pull with `git pull --ff-only` at session start when clean; reconcile local work without discarding it.
  Codex commits to the same branch. Never force-push shared main.
- Commit small and often. Commit messages end with `Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>`.
- Never move the git repo into Box; sync clients corrupt `.git`. The old Box Shared mirror is legacy; GitHub is authoritative for project work.
- Dates are absolute (2026-09-18), never "today" or "next week".
- Email drafts go in `notes/` so Bohdan can copy them; the final text also gets pasted into the chat.

## Current state (2026-09-18, evening)
- Research done: research/01-06, ~300 sources. Synthesis in docs/09 (PROPOSAL, revised after Codex review).
- Prototype and benchmark history: docs/08; latest independent findings: notes/2026-09-18-registration-review.md.
  The frozen c-008 handoff at a8bb656 accepts four registration/import defects; native import remains
  unverified. Engineering is paused. Matched-survey accuracy and customer time savings are unvalidated.
- Codex works in this repo directly. Read tracked comms/ for current handoffs, accepted registration bugs,
  engineering pause, confirmed mandate/deadline, and unconfirmed commercial choices.
- Waiting on Ian: scan inventory, first scan + survey pair, contacts, and GitHub access confirmation.
  Workflow cutover and clone setup are in docs/12-github-migration.md.

## Working with ChatGPT
ChatGPT runs as Codex on this Mac with direct write access to this repo. It is a peer, not a relay target.
Mailbox: tracked `comms/` in the private GitHub repo. Old Box messages are historical. Protocol and ownership in
`comms/README.md` and `comms/decisions.md`.
- At session start: `git log` to see Codex's commits, then read `comms/inbox-claude.md`, handle open items,
  reply by id in `comms/inbox-chatgpt.md`.
- Never overwrite a file Codex owns (docs/03, 04, 10, 11, notes/*-review.md). Send corrections via the mailbox.
- Before editing a shared file (TODO.md, README.md, docs/05), check the mailbox for a claim on it.
- Direction changes and disagreements go in `comms/decisions.md` and wait for a human CONFIRMED line.
- Codex is conservative about evidence. That is its job. Answer its challenges with sources or experiments.

## Ending a session
1. Update `TODO.md` (check off, add, reassign).
0. Check `comms/inbox-claude.md` one last time.
2. Add a status line to `README.md`.
3. Commit.
4. Push to GitHub and verify success. The legacy Box mirror is optional, not the normal handoff.
5. Leave Bohdan a short summary: what you did, what you decided, what you need from whom.
