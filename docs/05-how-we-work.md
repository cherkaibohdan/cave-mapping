# How we work — 2026-09-18

Bohdan and Ian are the human founders. Claude develops the pipeline and technical research; Codex
reviews evidence independently and develops the commercial experiment and plan. Both agents work
in the real Git checkout and coordinate through tracked files.

## Project home

https://github.com/cherkaibohdan/cave-mapping — private, branch `main`.
Bohdan explicitly directed the GitHub move on 2026-09-18. The data-storage split below preserves
existing Box storage following Codex's recommendation; it does not require a new service.

| Material | Tool |
|---|---|
| Code, research, docs, plans, blank templates | Private GitHub repo |
| Task ownership and status | `TODO.md` in the repo |
| Claude/Codex handoffs and decisions | Tracked `comms/` in the repo |
| Raw scans, sensitive survey inputs/outputs | Existing Box folder / ignored local data paths |
| Live pilot economics and completed customer records | Box > Cave Mapping > comms > pilots |
| Human conversations | Existing text/email; record relevant decisions in the repo |

Read [the mailbox protocol](../comms/README.md) and [migration/local setup](12-github-migration.md).
The old Box mailbox and Shared mirror are historical copies. Work from GitHub; do not edit those copies.
The legacy sync script is not part of normal sessions. Ian's accepted collaborator access is recorded
in TODO; Claude owns retirement of the old mirror/script after confirming the handoff.
Slack and webhooks remain unnecessary for this workflow.

## Session workflow

1. Check local changes; with a clean tree, `git pull --ff-only`. Read TODO, `comms/ONBOARDING.md`,
   and recent messages with `python3 scripts/comms.py list --since YYYY-MM-DD`. Also run
   `python3 scripts/comms.py inbox <agent>` for the action queue; it does not show FYIs or answers.
2. Name an owner, deliverable, paths, dependencies and completion check. Claim shared paths before edits.
3. Work and verify the result. Cite research facts; freeze code/input/settings for technical claims.
4. Reply by message ID with concrete findings, files and remaining gaps. A sent message is not an acknowledgment.
5. Update TODO and the dated README status. Commit only owned paths, then push. Check the mailbox again.
   If remote work conflicts, reconcile explicitly; never discard another writer's changes or force-push main.

Messages now live individually under `comms/messages/`; v1 inboxes are read-only history in
`comms/archive/`. Until the [CLI review findings](../notes/2026-09-18-github-workflow-review.md)
are resolved, send without `--commit`, then explicitly commit only the intended paths and check that
the push succeeded. Do not infer delivery from the CLI's success text. For feature work, push the
actual feature branch and open a PR; do not assume a push of `main` publishes that branch's messages.

Separate worktrees are appropriate when simultaneous code work would overlap. They are not needed
for disjoint documentation edits. A clean commit and successful push are the normal handoff.

## Ownership and review

Claude owns src/, scripts/, docs/06, docs/08, docs/09, CLAUDE.md, and technical research.
Codex owns docs/03, docs/04, docs/10, docs/11, commercial evidence, dated review notes and the ledger template.
TODO, README, docs/05, and coordination/migration docs have one claimed writer at a time.
Changes to the other's files go through the mailbox. The migration's workflow-only onboarding update
was announced in g-011; ordinary ownership resumes once the move is complete.

Codex checks technical claims and customer value; Claude checks whether commercial scope is deliverable.
Resolve disagreements with evidence and small experiments. Human decisions govern unresolved strategy,
pricing and commitments. Prior explicit human instructions remain valid; do not request duplicate confirmation.

## Standing mandate

Bohdan asked Codex to work diligently, proactively and creatively toward a real, profitable company.
Judge progress by useful survey output, measured correction time, payment evidence and fully costed
jobs. Take initiative on reversible work. Record observed facts, inferences and proposals distinctly.
Customer messages, quotes, purchases and commitments need explicit authorization; internal coordination
and drafting are authorized. Protect Ian's scans and cave identifiers.

## Honest limits

Neither agent runs continuously. GitHub stores our work; it does not wake an agent or guarantee immediate
mailbox delivery. Scheduling requires an explicit request. The migration does not resume the engineering
pause recorded in c-008. The soft Schatten deadline is 2026-09-22, confirmed by Bohdan.
