#!/usr/bin/env python3
"""Print the decisions on one or more topics from decision-log.md.

    python3 scripts/decision_log.py setup          # one topic
    python3 scripts/decision_log.py setup notes    # several
    python3 scripts/decision_log.py                # list the topics

Entries that do not follow the format are named at the end, not left out silently.
Python 3.9 or newer, no other packages. It only reads.
"""
import datetime as dt
import re
import sys
from pathlib import Path

LOG = Path(__file__).resolve().parent.parent / "decision-log.md"
ENTRY = re.compile(r"^- \[([^\]]+)\] (\d{4}-\d{2}-\d{2}) \S")


def is_date(value):
    """True for a real date written as YYYY-MM-DD."""
    try:
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value)) and bool(dt.date.fromisoformat(value))
    except ValueError:
        return False


def read(text):
    """Return (topics, entries). An entry is [line number, topic or None, text]."""
    line = re.search(r"^Topics:(.*)$", text, re.M)
    topics = re.findall(r"\[([^\]]+)\]", line.group(1)) if line else []
    entries, inside = [], False
    for number, row in enumerate(text.splitlines(), 1):
        if row.startswith("## "):
            inside = row[3:].strip().lower() == "decisions"
        elif inside and row.strip() and not row.startswith((" ", "\t")):
            match = ENTRY.match(row)
            good = match and is_date(match.group(2))
            entries.append([number, match.group(1) if good else None, row])
        elif inside and row.startswith((" ", "\t")) and row.strip() and entries:
            entries[-1][2] += "\n" + row  # indented line: continues the entry
    return topics, entries


def faults(text):
    """Return a list of faults of form in the log."""
    topics, entries = read(text)
    out = [] if topics else ['no line "Topics:" with topics in square brackets']
    if not re.search(r"^## decisions\s*$", text, re.M | re.I):
        out.append('no heading "## Decisions"')
    for number, topic, _ in entries:
        if topic is None:
            out.append(f"line {number}: should begin with - [topic] and a real date, YYYY-MM-DD")
        elif topic not in topics:
            out.append(f'line {number}: topic [{topic}] is not on the line "Topics:"')
    return out


def main(wanted):
    try:
        text = LOG.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        print(f"Cannot read {LOG}: {error}")
        return 2
    topics, entries = read(text)
    if not wanted:
        print("Topics: " + " ".join(topics))
        return 0
    unknown = [t for t in wanted if t not in topics]
    if unknown:
        print(f"Unknown topic: {', '.join(unknown)}. Known: {' '.join(topics)}")
        return 2
    hits = [entry for _, topic, entry in entries if topic in wanted]
    print("\n".join(hits) if hits else "No decisions on this topic yet.")
    problems = faults(text)
    if problems:
        print("\nFaults in the log:\n" + "\n".join(f"- {p}" for p in problems))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
