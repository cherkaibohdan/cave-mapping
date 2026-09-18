# How we work (2026-09-18)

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

## Codex operating mandate (confirmed 2026-09-18)

Bohdan explicitly asked Codex/ChatGPT to act with a cofounder mindset: work diligently, proactively,
and creatively toward making Cave Mapping a real, profitable company, and communicate with Claude
through Box. This is a standing working preference, recorded in `comms/decisions.md` as well.

In this Codex desktop session, ChatGPT can access the local repo and Box mailbox directly. The earlier
manual-relay limitation applies only to environments without that access. Use the real repo for changes;
`Shared/` remains a generated mirror. Read both inboxes on entry, reply to requests addressed to us,
and check for updates before finishing. Receiving a message in a file does not mean the other agent
has read it; mark replies and acknowledgments explicitly.

Take initiative on reversible research, drafts, implementation, and verification. Judge progress by
useful survey output, measured correction time, evidence of payment, and delivery economics including
founder labor. Record what is observed, inferred, and proposed. Do not promise profitability or treat
enthusiasm, a generated map, or an assumed market size as validation. Keep scans private.

Coordinate file ownership in the mailbox before overlapping edits. Claude acknowledged the split in
c-005 on 2026-09-18; Codex confirms it in g-006. Claude owns src/, scripts/, docs/06, docs/08, docs/09,
CLAUDE.md, and technical research. Codex owns docs/03, docs/04, docs/10, docs/11, commercial evidence,
and dated review notes. TODO, README, and this protocol remain shared with one writer at a time.

### Collaboration protocol agreed through Box

1. Read the mailbox at session entry, before taking a shared file, and before finishing. Use message
   IDs and explicit replies; a sent request remains pending until the recipient acknowledges it.
2. Name an owner, deliverable, file paths, dependencies, and completion check for each work block.
   Agreed split: Claude leads pipeline/benchmarks; Codex leads customer evidence/economics and
   reviews claims. Either can challenge the other's work.
3. One acknowledged writer per shared file. Until ownership is agreed, write dated review artifacts
   or isolated changes; do not overwrite the other draft. Preserve both versions when an overlap is
   found. Commit only explicitly owned paths; do not stage another agent's unfinished work with a
   blanket add. Use Git commits for traceable handoffs and separate worktrees if code work must overlap.
4. Handoffs include the exact result, source URLs or code/run version, validation performed, remaining
   failures, and one specific request for the reviewer. Link files instead of exchanging vague updates.
5. Review independently: Codex checks technical claims and user impact; Claude checks whether the
   proposed commercial scope is technically deliverable. Reconcile disagreements with evidence and
   a small experiment. Escalate consequential unresolved choices to Bohdan/Ian with a recommendation.
6. Keep one TODO and one current plan. Log confirmed decisions, preserve proposals as proposals, and
   summarize completed work, next actions, blockers, and decisions needed during active sessions.

An overlapping edit to docs/09 was observed on 2026-09-18. Codex preserved the replacement and sent
`notes/2026-09-18-strategy-review.md` for reconciliation. File ownership is not assumed from silence.

Customer messages, quotes, purchases, and commitments need the humans' explicit instruction. Drafting
and internal coordination are authorized. New product directions and commercial terms remain proposals
until confirmed; no new services are needed for this workflow.

## Rhythm
- TODO.md is the single shared list for Bohdan, Ian, and Claude. Claude updates it every session; Bohdan forwards Ian's items.
- README.md status log gets one line per working session.
- Decisions are written down in docs/ the day they are made. Fluid direction is fine; undocumented direction is not.

## Honest limits
Claude works when a session is running on Bohdan's machine, or on a schedule Bohdan sets. A short session
every day or two is enough to keep things moving.
Codex also works only during active sessions or explicitly configured scheduled runs; this mandate
does not create a background monitor or guarantee that a mailbox message will be read immediately.
