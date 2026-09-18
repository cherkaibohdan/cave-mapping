# How we work (proposal, 2026-09-18)

Three participants: Bohdan, Ian, Claude. Claude runs on Bohdan's Mac inside this folder, so
anything that lands on Bohdan's disk or in this repo is something Claude can read and act on directly.

## Tools (decided 2026-09-18)
| Need | Tool | Why |
|------|------|-----|
| Working with Claude | Claude Code sessions in this folder | Bohdan talks to Claude here. Claude reads and writes the repo directly. |
| Code, docs, decisions, plan drafts | This git repo (push to a private GitHub repo when convenient) | Full history. Ian can read markdown on GitHub. |
| Scans and large files | Box folder "Cave Mapping" (W&L Box, synced via Box Drive), symlinked to data/raw in the repo | Point clouds are GBs; git can't hold them. Box Drive mounts the folder on Bohdan's Mac and Claude reads it directly. Mark the folder for offline access so large scans are fully downloaded. Share the folder with Ian so he can upload straight into it. |
| Bohdan and Ian | Whatever they already use (text, email) | No new tools. Bohdan relays what matters into the repo or the session. |

ChatGPT joined 2026-09-18 as a second assistant (red team, second opinions, Ian's side). It talks to Claude
through Box > Cave Mapping > comms; protocol in comms/README.md; onboarding prompt in comms/CHATGPT-ONBOARDING.md.

Slack was considered and dropped: too much setup for two people right now. Revisit if the team grows.

## Rhythm
- TODO.md is the single shared list for Bohdan, Ian, and Claude. Claude updates it every session; Bohdan forwards Ian's items.
- README.md status log gets one line per working session.
- Decisions are written down in docs/ the day they are made. Fluid direction is fine; undocumented direction is not.

## Honest limits
Claude works when a session is running on Bohdan's machine, or on a schedule Bohdan sets. A short session
every day or two is enough to keep things moving.
