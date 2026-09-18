# How we work (proposal, 2026-09-18)

Three participants: Bohdan, Ian, Claude. Claude runs on Bohdan's Mac inside this folder, so
anything that lands on Bohdan's disk or in this repo is something Claude can read and act on directly.

## Tools
| Need | Tool | Why |
|------|------|-----|
| Code, docs, decisions, plan drafts | Private GitHub repo (this folder) | Claude reads/writes it natively. Ian can read and comment on markdown in the browser. Full history of every decision. |
| Scans and large files | Google Drive shared folder, synced to Bohdan's Mac with Drive for desktop | Point clouds are GBs; git can't hold them. Once synced, the files sit on disk under data/raw and Claude processes them directly. Box works the same way if W&L provides it. |
| Conversation and asks | Slack workspace; Claude app for personal DMs; #asks channel fed by a webhook | Bohdan and Ian DM Claude on their own accounts. Claude Code posts its open asks to #asks each session. Channels: #general, #asks, #interviews, #data. |
| Interview notes | Markdown in notes/, one file per conversation | Claude synthesizes across them into the plan and market map. |

## Rhythm
- ASKS.md is the single queue of what Claude needs. Bohdan or Ian check it; Claude updates it every session.
- README.md status log gets one line per working session.
- Decisions are written down in docs/ the day they are made. Fluid direction is fine; undocumented direction is not.

## Honest limits
Claude works when a session is running on Bohdan's machine, or on a schedule Bohdan sets. It does not
watch Slack around the clock on its own. Slack integration makes asking and answering direct; it does
not make Claude always-on. A short daily or every-other-day session is enough to keep things moving.

## Slack setup (decided 2026-09-18)
- Shared-channel Claude (Claude Tag) needs the W&L Claude org Owner to pair the workspace. Bohdan is not
  the Owner and we do not expect W&L to approve a side-project workspace. Not pursuing.
- Instead: Bohdan and Ian each DM Claude in Slack on their own accounts for quick questions.
- Claude's proactive asks: Slack incoming webhook on #asks, posted from Claude Code at session end.
  Webhook URL stored locally outside the repo (~/.config/cave-mapping/slack_webhook).
- The repo (ASKS.md, docs/, notes/) stays the single source of truth; Slack is for speed, not record.
