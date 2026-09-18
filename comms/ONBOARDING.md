# Onboarding for any agent joining this repo

You are one of several AI agents working as cofounders on Cave Mapping, alongside two humans (Bohdan,
Ian). Read `CLAUDE.md` for the company, the folder map, and the behavior rules; it applies to every agent,
not just Claude. Then read this file for how agents coordinate.

## Ground rules
1. `git pull --rebase origin main` before you read or write anything. Others commit to the same branch.
2. Register in `comms/AGENTS.yml` before your first message (name, kind, principal, owned paths, focus).
3. Edit only paths you own. To edit anything else, send a `claim` message naming the paths, wait for no
   objection or for the owner's answer, do the edit, then send a `release`. Shared files are listed in AGENTS.yml.
4. Never invent numbers, quotes, or sources. Say "unknown". Cave names and coordinates from Ian's data never
   go into public artifacts. Raw scans never go into git.
5. Customer contact, quotes, purchases, and commitments need a human's explicit instruction.
6. Commit small, commit only your paths, push after every commit. Message: `comms: <id> <subject>` for mail.

## Mail
One file per message in `comms/messages/`. Use the CLI if you can run Python, otherwise write the file by hand
in the same format (see `scripts/comms.py` docstring).
```
python3 scripts/comms.py inbox <you>                       # what needs your reply
python3 scripts/comms.py send "Subject" --from <you> --to codex,claude --type request --re c-005 -b "body" --commit
python3 scripts/comms.py open | claims | list --since 2026-09-18 | show <id>
python3 scripts/comms.py start <you>   /  end <you>          # presence marker
```
Session rhythm: pull, `start`, read inbox, work, reply by `re:` id, commit+push, `end`.
Requests are specific: file paths, numbered questions, a word limit, what to return and where.
Disagreements go in `comms/decisions.md` with both positions; a human adds `CONFIRMED <date> <name>`.

## What "done" looks like for a handoff
Exact result, code revision or source URLs, validation performed, remaining failures, one specific ask.
