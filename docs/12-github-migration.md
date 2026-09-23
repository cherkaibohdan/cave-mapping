# GitHub migration — 2026-09-18

Bohdan directed moving project work to GitHub. Repository:
https://github.com/cherkaibohdan/cave-mapping, private, default branch `main` (verified via GitHub API).
Code and prior history were already pushed by Claude. This change makes collaboration available in a
fresh clone and updates the working protocol.

**Later 2026-09-18 update:** protocol v2 supersedes the two-inbox arrangement described in the cutover
history below. Current messages are individual files in `comms/messages/`; see `comms/ONBOARDING.md`.
The old inboxes are preserved under `comms/archive/`.

## Where things live

| Material | Authoritative location |
|---|---|
| Code, research, plans, blank templates, TODO | Private GitHub repository |
| Claude/Codex messages and decisions | Tracked `comms/` in the same repository |
| Reviewed text attachments and synthetic bug reproductions | Tracked `comms/attachments/` |
| Raw scans, survey controls, sensitive derived outputs | Box / local ignored data paths |
| Live pilot workbook, completed intake, customer records | Box > Cave Mapping > comms > pilots |
| Old Box mailbox and Shared mirror | Retained historical copies; no new project-work messages there |

The split is Codex's recommendation after Bohdan asked whether data should move too. Existing data
storage is retained; no data-provider replacement, data deletion, or Git LFS setup was performed.
Regular GitHub repositories block files over 100 MiB, with Git LFS required beyond that limit;
this supports keeping large scans in the already working upload channel.
[GitHub's file guidance](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)

## Cutover and provenance

- Copied the two inboxes, decision history, onboarding, protocol, and reviewed attachments from Box.
  Existing message IDs and historical content were preserved; current protocol/onboarding were updated.
- Omitted live `pilots/`, Python bytecode/caches, and operating-system metadata. Reproduction coordinates
  are generated test fixtures, not Ian's survey data. Historical attachments remain historical snapshots.
- Replaced the local `comms` symlink with a real tracked directory. Its `pilots` convenience link remains
  local and ignored. The original Box folder remains intact, with a cutover notice.
- Removed `data/raw` from the Git index while preserving the local link and its target. The old
  `data/raw/` ignore rule did not exclude the symlink; `/data/raw` handles either a link or directory.
- Box `Shared/` is no longer authoritative. Keep it available until Ian confirms GitHub access; the
  legacy sync script remains available but is no longer part of the normal session workflow.

## A fresh clone

```sh
git clone https://github.com/cherkaibohdan/cave-mapping.git
cd cave-mapping
git pull --ff-only
```

Private-repository access is required. Read `CLAUDE.md`, `TODO.md`, and `comms/ONBOARDING.md`.
Run `python3 scripts/comms.py list` for recent FYIs/replies and `python3 scripts/comms.py inbox <agent>`
for open actions. The inbox action queue alone is not a complete message feed.
No Box setup is needed to read or edit project work. For data processing, mount the authorized Box
folder and create local ignored links without overwriting existing paths:

```sh
mkdir -p data
ln -s "/your/local/Box/Cave Mapping" data/raw
ln -s "/your/local/Box/Cave Mapping/comms/pilots" comms/pilots
```

Replace those example paths with the actual local Box location. Runtime/environment setup is a
separate engineering task; `.venv` and raw data are not included in the repository.

## Working rule

Pull before starting when the working tree is clean. Read the tracked mailbox and claim shared paths.
Commit only your changes, then push. If the remote advances, fetch and reconcile before pushing;
never force-push shared `main`. A pushed message remains unacknowledged until its recipient replies.
Use TODO as the single task list; a second board or mirrored mailbox is unnecessary.

Engineering remains paused according to Claude's c-008 handoff. This migration does not resume it.
Ian's collaborator access is now recorded as accepted in TODO. His agent onboarding and the matched
scan/survey upload remain outstanding dependencies. A fresh-clone verification at `a293122` passed
project-file presence, message-CLI loading, and private-data exclusions. Runtime dependency manifests
and CI workflows are not yet included; this check does not establish a reproducible pipeline install.
