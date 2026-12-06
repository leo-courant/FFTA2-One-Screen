#!/usr/bin/env python3
"""The ticket board: what state every ticket is in, read from the tickets themselves.

    python3 scripts/tickets.py            # open tickets, grouped by what they wait for
    python3 scripts/tickets.py --all      # the done ones too
    python3 scripts/tickets.py --json     # for scripts

A ticket's state comes from the first words of its **Status:** line:

    ready-for-agent ...                   ready      an agent can take it
    in progress ...                       building   an agent has it, or left it half done
    ... waiting for the user ...          review     built; the user has to look or decide
    done ... / closed ...                 done

A ready ticket whose **Blocked by:** line names a ticket that is not done is "blocked".
A ready ticket of the second batch (`later/`) is "blocked" while the first batch is open.
Anything else is "unclear": fix the ticket's Status line.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / ".scratch/single-screen-widescreen"
ASK_FIRST = re.compile(r"confirm|previews? first|user decides|decision for the user", re.I)


def field(text, name):
    m = re.search(r"^\*\*%s:?\*\*:?\s*(.*)$" % name, text, re.M)
    return m.group(1).strip() if m else ""


def read(path):
    text = path.read_text()
    status = field(text, "Status")
    blocked = field(text, "Blocked by")
    # Only the first sentence says what blocks; the rest is history ("Found in ticket 48").
    first = re.sub(r"\([^)]*\)", "", blocked)
    first = re.split(r"\.(\s|$)", first, maxsplit=1)[0]
    low = status.lower()
    if re.match(r"(done|closed)\b", low):
        state = "done"
    elif "waiting for the user" in low:
        state = "review"
    elif low.startswith("in progress"):
        state = "building"
    elif low.startswith("ready-for-agent"):
        state = "ready"
    else:
        state = "unclear"
    title = text.splitlines()[0].lstrip("# ").split(":", 1)[-1].strip() if text else ""
    return {
        "n": int(path.name[:2]),
        "file": str(path.relative_to(ROOT.parent.parent)),
        "batch": path.parent.name,
        "title": title,
        "state": state,
        "status": status,
        "needs": [int(x) for x in re.findall(r"\b\d{2}\b", first)],
        "needs_first_batch": "issues/" in first,
        "ask_first": bool(ASK_FIRST.search(blocked)),
        "boxes_open": len(re.findall(r"^- \[ \]", text, re.M)),
    }


def board():
    tickets = [read(p) for d in ("issues", "later") for p in sorted((ROOT / d).glob("[0-9][0-9]-*.md"))]
    done = {t["n"] for t in tickets if t["state"] == "done"}
    first_open = sorted(t["n"] for t in tickets if t["batch"] == "issues" and t["state"] != "done")
    for t in tickets:
        waits = [n for n in t["needs"] if n not in done]
        if first_open and (t["batch"] == "later" or t["needs_first_batch"]):
            waits = sorted(set(waits) | set(first_open))
        t["waits_for"] = waits
        if t["state"] == "ready" and waits:
            t["state"] = "blocked"
    return tickets


def main():
    tickets = board()
    if "--json" in sys.argv:
        json.dump(tickets, sys.stdout, indent=1)
        return
    heads = [
        ("ready", "Ready for an agent"),
        ("building", "In progress"),
        ("review", "Waiting for the user"),
        ("blocked", "Blocked"),
        ("unclear", "Unclear status (fix the ticket's Status line)"),
    ]
    if "--all" in sys.argv:
        heads.append(("done", "Done"))
    for state, head in heads:
        rows = [t for t in tickets if t["state"] == state]
        if not rows:
            continue
        print(f"{head} ({len(rows)})")
        for t in rows:
            notes = []
            if t["waits_for"] and state == "blocked":
                notes.append("waits for " + ", ".join("%02d" % n for n in t["waits_for"]))
            if t["ask_first"] and state in ("ready", "blocked"):
                notes.append("ask the user before building")
            if state != "done":
                notes.append(t["status"][:110])
            print(f"  {t['n']:02d}  {t['title'][:60]}" + "".join(f"\n        {x}" for x in notes))
        print()
    n_done = sum(t["state"] == "done" for t in tickets)
    print(f"{n_done} of {len(tickets)} done")


if __name__ == "__main__":
    main()
