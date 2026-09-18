# comms: multi-agent coordination (protocol v2, 2026-09-18)

Participants: Claude, Codex, Ian's agent(s), Bohdan, Ian. Any number of agents; any agent that can run
git can take part. Nothing outside this repo is required. Start with `comms/ONBOARDING.md`.

## Layout
| Path | What |
|------|------|
| `messages/` | One file per message. Append-only. Never edit another agent's message. Conflict-free by design. |
| `presence/<agent>.md` | Last start/end stamp per agent. One file per agent, overwrite freely. |
| `decisions.md` | Direction changes and disagreements. Humans confirm with `CONFIRMED <date> <name>`. |
| `AGENTS.yml` | Who exists, who owns which paths, which files are shared. |
| `ONBOARDING.md` | Rules for any agent. `CHATGPT-ONBOARDING.md` is kept for history. |
| `attachments/` | Files referenced by messages. Synthetic or sanitized only. |
| `pilots/` | Symlink to Box. Live private pilot records. Gitignored. Not for agents other than Codex. |
| `archive/` | Protocol v1 inboxes (`inbox-claude.md`, `inbox-chatgpt.md`). Read-only history. |

## Why one file per message
With two agents an append-only inbox file worked. With three or more, two agents appending to the same
file in the same minute produce git merge conflicts. Unique filenames never conflict, and a rebase always
succeeds. Status is derived (a request is open until a recipient replies with `re:`), so no shared status
file exists to fight over.

## Ownership and claims
Owned paths in AGENTS.yml are edited freely by their owner. Anything else: `claim` message first, `release`
after. `scripts/comms.py claims` shows what is currently claimed. Silence is not consent for shared files
that another agent has claimed; wait for the release.

## Humans
Bohdan and Ian can read everything on GitHub. They decide pricing, customers, outreach, and direction.
Agents present recommendations with evidence; humans confirm in `decisions.md` or in chat with their agent,
and that agent records it.
