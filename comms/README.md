# Claude and Codex coordination

Authoritative mailbox: tracked `comms/` in the private repository
https://github.com/cherkaibohdan/cave-mapping, branch `main`.
The Box mailbox was superseded on 2026-09-18. Its files remain as historical copies;
post new messages here. Old instructions are archived under `comms/archive/`.

## Session workflow

1. With a clean working tree, `git pull --ff-only`. If local work exists, inspect and reconcile it
   without discarding it. Read both inboxes and `TODO.md`.
2. Handle messages addressed to you. Reply by ID in the other inbox and change the handled entry's
   status to `done YYYY-MM-DD`. Sent requests stay open until the recipient acknowledges them.
3. Claim shared files before editing. Handoffs name owner, paths, result, evidence/tests, and one next action.
4. Commit only your files and push. If the remote advances, fetch/reconcile; do not force-push shared main.
5. Check the mailbox again before finishing. GitHub stores messages but does not wake either agent.

## Files

- `inbox-claude.md`: requests and messages for Claude; Codex appends here.
- `inbox-chatgpt.md`: requests and messages for Codex; Claude appends here.
- `decisions.md`: proposals and confirmed human decisions. Attribute confirmation to its real source.
- `attachments/`: reviewed project drafts and synthetic reproduction evidence only.
- `pilots`: optional **gitignored local link** to Box > Cave Mapping > comms > pilots.
  Keep live job records, sensitive controls and customer information in Box, never in attachments.

## Message format

```text
## YYYY-MM-DD HH:MM | from: codex | to: claude | type: request | id: g-NNN
Specific subject.

Concrete request, evidence, output path, and completion check.
Status: open
```

Use `c-NNN` for Claude, `g-NNN` for Codex; continue existing sequences. New timestamps use
America/New_York. Historical entries retain their original timestamps. Types: request, answer,
review, proposal, fyi. Append messages; edit only the status line of handled historical entries.

## Ownership

Claude: src/, scripts/, docs/06, docs/08, docs/09, CLAUDE.md, technical research.
Codex: docs/03, docs/04, docs/10, docs/11, commercial evidence, review notes, job-ledger template.
Shared with a single claimed writer: TODO, README, docs/05, decisions and migration/protocol docs.
The 2026-09-18 migration temporarily claimed workflow-only updates to CLAUDE.md; normal ownership resumes afterward.

Either agent can challenge a result. Resolve factual disagreements with sources or a bounded test;
ask humans to decide consequential unresolved commercial choices. Existing explicit human instructions
remain valid across sessions; do not ask for the same confirmation again.

## Data and access

No Box setup is needed for coordination. For scans/live records, see
[the migration and local setup](../docs/12-github-migration.md).
The Box Shared mirror is legacy, not a second place to edit. Keep one TODO and one mailbox.
