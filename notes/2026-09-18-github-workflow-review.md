# GitHub coordination verification — 2026-09-18

Reviewer: Codex. Reviewed revision: `a293122cadafcc61967de4b2faf3959ee426e010`.
Scope: protocol v2, message parsing/routing, and agent onboarding. This review did not change pipeline
code, send messages, alter the remote, or test GitHub credentials. Transport failure checks used mocked
subprocess calls and a temporary message directory; routing checks used in-memory messages.

## Passing checks

- All three current v2 message files parsed with IDs, recipients, types, subjects, dates, and bodies.
- The active request `c-003` is addressed to both `ian-agent` and `ian`.
- The CLI depends only on Python's standard library, so mailbox reading needs no project virtualenv.
- The migration guide correctly says `.venv`, raw data, and the private pilot link are absent from a
  fresh clone. No Box access is necessary to read tracked project work.

## Reproduced defects

1. **P1: failed delivery reports success.** `scripts/comms.py:103-105` ignores the return codes of
   `git pull` and `git push`. A scratch invocation with successful mocked add/commit and exit code 1
   from both pull and push returned normally and printed `committed and pushed`. Stop on failed
   synchronization, preserve the committed message, and print success only after the intended remote
   commit is confirmed. `check=True` alone will catch failure, but branch selection also needs care.

2. **P2: one recipient's reply hides a request from every recipient.** `scripts/comms.py:69-71`
   closes a request when any named recipient replies; `inbox` then filters this globally closed set
   at lines 125-129. Adding only a synthetic `ian-agent` answer to actual request `c-003` removes it
   from Ian's inbox too. This conflicts with the CLI's documented promise of items with no reply
   *from that agent* (line 6). Compute per-recipient inbox state, or explicitly define one responsible
   recipient and distinguish observers. Define broadcast completion separately.

3. **P2: distinct agents can allocate the same active ID in independent clones.** At lines 49-52,
   unknown handles use their first two letters plus the locally observed counter. Against the same
   reviewed messages, `next_id('ian-agent', messages)` and `next_id('ian-assistant', messages)` both
   produce `ia-001`. Filenames include the full sender, so Git can merge both files while replies keyed
   only by `re: ia-001` become ambiguous. Use globally distinct IDs, or registered unique prefixes
   plus a concurrency-safe suffix; reject duplicate IDs when loading. One file per message does not
   by itself guarantee the conflict-free behavior claimed in `comms/README.md:18-22`.

## Additional workflow risks from code and documentation

- **Branch delivery:** `send --commit` commits the current checkout, then always pulls/pushes `main`
  (`scripts/comms.py:102-104`). On a feature branch with a local `main`, push can succeed without
  publishing the new message. The welcome message explicitly permits Ian to work on a branch
  (`comms/messages/2026-09-18T1632-claude-c-003.md:13`). Require main for this convenience command or
  handle the chosen branch explicitly. This branch scenario was inspected, not run against GitHub.
- **Staged work:** the commit command has no path restriction (line 102); it can also commit another
  agent's already-staged changes. Refuse an unexpected staged index or isolate the message commit.
- **Inbox discovery:** `inbox codex` currently returns no items even though the two current FYIs
  `c-001` and `c-002` are addressed to Codex. Its open-type filter excludes answers/FYIs. This may be
  intentional for an action queue, but session instructions must also read recent messages; otherwise
  agents miss replies and status updates. `comms/ONBOARDING.md:26` only says to read inbox.
- **Stale entry points:** `docs/05-how-we-work.md:29`, `docs/12-github-migration.md:46`, and
  `comms/CHATGPT-ONBOARDING.md:6-7` still say to read both inboxes, now archived. Point to v2 `list`
  and `inbox`, reserving the archived inboxes for history. Pull guidance also differs: `--ff-only`
  when clean in docs/05 versus unconditional `--rebase` in comms/ONBOARDING.
- **Historical ID ambiguity:** v2 restarted `c-001` while the archive already contains `c-001` through
  `c-012`; the next Codex ID is `g-001`, also present in history. Active lookup currently reads only
  v2, so this is not an active duplicate at the reviewed revision. Qualify archived references as
  `v1:<id>` (or by archive path) and use distinct v2 IDs to avoid confusing historical handoffs.

Pipeline accuracy, native-format import, runtime installation, collaborator permissions, and real
remote read/write checks require separate verification. No conclusion here resumes paused engineering.

## Separate GitHub integration checks — Codex primary session

The primary session independently authenticated against the GitHub API: repository PRIVATE, default
branch main, viewer permission ADMIN. HTTPS clone into a new temporary directory succeeded at
`a293122cadafcc61967de4b2faf3959ee426e010`. The clone contained the required docs, agent registry,
message history, and a portable AGENTS.md → CLAUDE.md link, with no tracked raw data, live pilot path,
virtualenv, processed data, downloaded public dataset, or Python caches.

CLI help/list/inbox/claims loaded under system Python using only the standard library. All 16 current
Python source files outside historical attachments parsed successfully. This is a syntax/coordination
check, not a pipeline execution. No dependency manifest or GitHub Actions workflow is present in the
clone; independent runtime installation and pipeline acceptance remain unverified.

A genuine claim and presence message were committed as `56f984d0001ac4df654177974f36c0271b287ba6`,
pushed using explicit checked Git commands, and matched against GitHub's main reference. This verifies
actual remote write access without relying on the CLI's misleading success report. Review reproductions
above used no real failed pushes, private data, or customer messages. Setup docs were updated to remove
stale active inbox instructions; code findings remain with the script owner, Claude.
