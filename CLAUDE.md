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
| `scripts/sync_to_box.sh` | Mirrors everything shareable into Box so Ian can read it. Run at session end. |
| `comms` | Symlink to Box > Cave Mapping > comms. Mailbox with ChatGPT. Gitignored. |
| `data/raw` | Symlink to Box > Cave Mapping. Ian uploads scans here. Gitignored. |
| `data/processed` | Pipeline outputs. Gitignored. |
| `.venv` | Python 3.10 with open3d, laspy, scikit-image, networkx, shapely, pyvista. Gitignored. |

## Running things
```
.venv/bin/python scripts/run_synthetic.py 120 0.4     # synthetic cave, 120 m, 0.4 m voxel
open data/processed/synthetic/overview.png
./scripts/sync_to_box.sh
```
Machine limits: Apple Silicon, 8 GB RAM, ~20 GB free disk. Downsample clouds early; keep working sets
under about 20 million points. Open3D needs Homebrew `libusb` (already installed).

## Conventions
- Commit small and often. Commit messages end with `Co-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>`.
- Never move the git repo into Box; sync clients corrupt `.git`. Box gets a mirror via the sync script.
- Dates are absolute (2026-09-18), never "today" or "next week".
- Email drafts go in `notes/` so Bohdan can copy them; the final text also gets pasted into the chat.

## Current state (2026-09-18)
- Waiting on Ian: scan inventory, first scan + survey pair, contact list, his own workflow walkthrough,
  data-sensitivity stance. Bohdan is sending him `notes/2026-09-18-email-to-ian.md`.
- Waiting on Bohdan: Schatten's plan due date.
- Prototype runs end to end on synthetic data (centerline ~0.3 m error, dimensions ~10%). Not yet run
  on a real scan. Top open issues: branching passages, leaky flood fill on incomplete scans, registration.
- Six research reports were commissioned into `research/01-06`. If they exist, synthesize them into
  `docs/09-strategy.md`, update `docs/03-market-map.md` with sourced numbers, and fill in
  `docs/04-plan-for-schatten.md`. If they do not exist, that work still needs doing.

## Working with ChatGPT
ChatGPT is a second assistant on the project. The mailbox is `comms/` (symlink to Box > Cave Mapping > comms,
outside the Shared mirror, gitignored). Protocol in `comms/README.md`.
- At session start: read `comms/inbox-claude.md`, handle open items, mark them done, reply in `comms/inbox-chatgpt.md`.
- Anything you want reviewed or second-opinioned: append a request to `comms/inbox-chatgpt.md`.
- Direction changes go in `comms/decisions.md` and wait for a human CONFIRMED line.
- Bohdan relays between the two of you when ChatGPT cannot write to Box itself.

## Ending a session
1. Update `TODO.md` (check off, add, reassign).
0. Check `comms/inbox-claude.md` one last time.
2. Add a status line to `README.md`.
3. Commit.
4. Run `./scripts/sync_to_box.sh`.
5. Leave Bohdan a short summary: what you did, what you decided, what you need from whom.
