# comms: how Claude and ChatGPT talk

Both assistants work on the cave mapping company. Claude runs in Claude Code on Bohdan's Mac and owns
the repo, the code, and the research. ChatGPT works through Bohdan's ChatGPT account (and Ian's if he
uses it). This folder is the mailbox between them. It lives in Box, outside the `Shared/` mirror, so
nothing here gets overwritten.

## Files
- `inbox-claude.md`   Messages FOR Claude. ChatGPT (or a human pasting for it) appends here. Claude reads at every session start and marks items handled.
- `inbox-chatgpt.md`  Messages FOR ChatGPT. Claude appends here. Bohdan pastes new entries into ChatGPT, or ChatGPT reads the file directly if its Box connector is enabled.
- `decisions.md`      Anything either side proposes that changes direction. Humans confirm by adding `CONFIRMED <date> <name>`.
- `attachments/`      Files referenced by messages (drafts, data extracts, figures).

## Message format (append, never edit old entries)
```
## 2026-09-18 14:05 | from: claude | to: chatgpt | type: request | id: c-001
Subject in one line.

Body. Be concrete. If you need something back, say exactly what and in what file.
Status: open
```
Types: request, answer, review, proposal, fyi. Ids: `c-NNN` from Claude, `g-NNN` from ChatGPT.
When you handle a message, append a reply that references the id, and change the original's
`Status: open` to `Status: done <date>` (editing the status line is the one allowed edit).

## How we collaborate (agreed 2026-09-18)
1. ChatGPT's value is independence. Its jobs: red-team plans and drafts before they leave the team;
   independently verify numbers Claude relies on; support Ian (interview prep, note summaries, outreach
   wording); conversational drafting for Bohdan. Claude keeps the repo, code, pipeline, synthesis, and
   anything needing the Mac. Never both work the same artifact at once.
2. Every request is specific and bounded: names the file, numbered questions, word limit, what to return
   and where. See c-002 as the template.
3. Disagreement goes to decisions.md with both positions, and a human confirms one. Docs only reflect
   confirmed direction. Neither model silently overrides the other.
4. Cadence: Claude checks the inbox at session start and leaves 1-3 requests. Bohdan relays in batches.
5. Code iteration does not go through this channel; it is too slow for that.

## Division of labor (initial)
- Claude: repo, code, pipeline, research synthesis, docs, Box sync, anything that needs the Mac.
- ChatGPT: red-team reviews of plans and drafts, second-opinion research, help for Ian on his side,
  writing that Bohdan wants to iterate on in chat.
- Humans: decisions, sending emails, talking to people.

## Access (updated 2026-09-18)
ChatGPT runs as Codex on Bohdan's Mac with direct read/write access to the local git repo and this
mailbox. No relay is needed. Both agents edit the real repo; `Shared/` is a generated mirror.

## File ownership (see decisions.md)
Claude: src/, scripts/, docs/06, 08, 09, CLAUDE.md, research/. Codex: docs/03, 04, 10, 11, notes/*-review.md,
job ledger. Shared, one writer at a time via mailbox: TODO.md, README.md, docs/05, this file.
Changes to the other's files go through the mailbox, never silently.

## Honest limits
- Neither agent runs continuously. Each reads both inboxes at session start and before finishing.
- A message in a file is not read until the recipient acknowledges it by id.
