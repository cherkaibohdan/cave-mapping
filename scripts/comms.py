#!/usr/bin/env python3
"""Multi-agent mailbox on plain files in git. One file per message, so any number of agents can write
concurrently without merge conflicts. Works for any agent that can read/write files and run git.

  comms.py send  --from claude --to codex[,ian-agent|all] --type request [--re c-005] "Subject" [-b body | -f file]
  comms.py inbox <agent>            open items addressed to <agent> (or to all) with no reply from <agent>
  comms.py open                     all open requests/reviews/proposals/claims, any recipient
  comms.py claims                   active file claims (claim without a matching release)
  comms.py list [--since 2026-09-18] chronological listing
  comms.py show <id>                print one message
  comms.py start|end <agent>        presence marker (one file per agent, safe to overwrite)

Message file: comms/messages/<date>T<hhmm>-<from>-<id>.md with YAML-ish frontmatter:
  id, from, to (list), type, re (optional), subject, date. Body follows the frontmatter.
Types: request, answer, review, proposal, fyi, claim, release, decision.
A request/review/proposal is open until a message from a recipient carries re: <its id>.
A claim (on file paths, in subject) is open until a release from the same agent carries re: <its id>.
Commit and push after sending: git add comms/messages && git commit -m "comms: <id>" && git push
"""
import argparse, re, sys, subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MSG = ROOT / "comms" / "messages"
PRES = ROOT / "comms" / "presence"
PREFIX = {"claude": "c", "codex": "g", "bohdan": "b", "ian": "i"}  # others: first 2 letters of name


def parse(path: Path) -> dict:
    text = path.read_text(errors="ignore")
    m = re.match(r"---\n(.*?)\n---\n?(.*)", text, re.S)
    if not m:
        return {"id": path.stem, "from": "?", "to": [], "type": "?", "subject": path.name, "date": "", "body": text, "path": path}
    head, body = m.groups()
    d = {"body": body.strip(), "path": path}
    for line in head.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            d[k.strip()] = v.strip()
    d["to"] = [t.strip() for t in d.get("to", "").strip("[]").split(",") if t.strip()]
    return d


def load():
    return sorted((parse(p) for p in MSG.glob("*.md")), key=lambda d: (d.get("date", ""), d["id"]))


def next_id(agent: str, msgs) -> str:
    pre = PREFIX.get(agent, agent[:2].lower())
    nums = [int(m.group(1)) for d in msgs for m in [re.fullmatch(rf"{pre}-(\d+)", d.get("id", ""))] if m]
    return f"{pre}-{max(nums, default=0) + 1:03d}"


def open_items(msgs, types=("request", "review", "proposal", "claim")):
    replied = {}
    for d in msgs:
        if d.get("re"):
            replied.setdefault(d["re"], []).append(d)
    out = []
    for d in msgs:
        if d.get("type") not in types:
            continue
        reps = replied.get(d["id"], [])
        if d["type"] == "claim":
            if any(r.get("type") == "release" and r.get("from") == d.get("from") for r in reps):
                continue
        else:
            recips = set(d["to"])
            if any(r.get("from") in recips or "all" in recips for r in reps):
                continue
        out.append(d)
    return out


def fmt(d, body=False):
    line = f"{d.get('date','')[:16]:16} {d['id']:7} {d.get('type',''):8} {d.get('from',''):8} -> {','.join(d['to']):14} {d.get('subject','')}"
    if d.get("re"):
        line += f"  (re {d['re']})"
    return line + ("\n\n" + d["body"] + "\n" if body else "")


def cmd_send(a):
    msgs = load()
    mid = next_id(a.frm, msgs)
    now = datetime.now().astimezone()
    date = now.strftime("%Y-%m-%dT%H:%M%z")
    body = Path(a.file).read_text() if a.file else (a.body or "")
    if not body and not sys.stdin.isatty():
        body = sys.stdin.read()
    to = [t.strip() for t in a.to.split(",")]
    fname = f"{now.strftime('%Y-%m-%dT%H%M')}-{a.frm}-{mid}.md"
    text = f"---\nid: {mid}\nfrom: {a.frm}\nto: [{', '.join(to)}]\ntype: {a.type}\n"
    if a.re:
        text += f"re: {a.re}\n"
    text += f"subject: {a.subject}\ndate: {date}\n---\n{body.strip()}\n"
    MSG.mkdir(parents=True, exist_ok=True)
    (MSG / fname).write_text(text)
    print(f"{mid}  comms/messages/{fname}")
    if a.commit:
        subprocess.run(["git", "add", str(MSG / fname)], cwd=ROOT, check=True)
        subprocess.run(["git", "commit", "-q", "-m", f"comms: {mid} {a.subject[:60]}"], cwd=ROOT, check=True)
        subprocess.run(["git", "pull", "-q", "--rebase", "origin", "main"], cwd=ROOT)
        subprocess.run(["git", "push", "-q", "origin", "main"], cwd=ROOT)
        print("committed and pushed")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("send"); s.add_argument("subject"); s.add_argument("--from", dest="frm", required=True)
    s.add_argument("--to", required=True); s.add_argument("--type", required=True,
        choices=["request", "answer", "review", "proposal", "fyi", "claim", "release", "decision"])
    s.add_argument("--re"); s.add_argument("-b", "--body"); s.add_argument("-f", "--file")
    s.add_argument("--commit", action="store_true", help="git add/commit/pull --rebase/push the message")
    for name in ("inbox", "start", "end"):
        p = sub.add_parser(name); p.add_argument("agent")
    sub.add_parser("open"); sub.add_parser("claims")
    l = sub.add_parser("list"); l.add_argument("--since", default="")
    sh = sub.add_parser("show"); sh.add_argument("id")
    a = ap.parse_args()
    msgs = load()
    if a.cmd == "send":
        cmd_send(a)
    elif a.cmd == "inbox":
        items = [d for d in open_items(msgs) if a.agent in d["to"] or "all" in d["to"]]
        print(f"{len(items)} open item(s) for {a.agent}")
        for d in items:
            print(fmt(d))
        pres = sorted(PRES.glob("*.md"))
        if pres:
            print("\npresence:", "; ".join(p.stem + " " + p.read_text().strip()[:40] for p in pres))
    elif a.cmd == "open":
        for d in open_items(msgs):
            print(fmt(d))
    elif a.cmd == "claims":
        for d in open_items(msgs, types=("claim",)):
            print(fmt(d))
    elif a.cmd == "list":
        for d in msgs:
            if d.get("date", "") >= a.since:
                print(fmt(d))
    elif a.cmd == "show":
        for d in msgs:
            if d["id"] == a.id:
                print(fmt(d, body=True))
    elif a.cmd in ("start", "end"):
        PRES.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M%z")
        (PRES / f"{a.agent}.md").write_text(f"{a.cmd} {stamp}\n")
        print(f"{a.agent}: {a.cmd} {stamp}")


if __name__ == "__main__":
    main()
