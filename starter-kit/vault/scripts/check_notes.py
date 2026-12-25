#!/usr/bin/env python3
"""List faults of form in the notes. It only reads; it never changes a file.

    python3 scripts/check_notes.py

Checks: broken links, header fields, a missing "## Related", placeholders left
over from a template, two notes with the same name, notes that cannot be reached
from home.md by following links, projects not updated for 30 days, files waiting
in the inbox, files it cannot read, and faults in the decision log.
Not checked: web addresses, and the part of a link after "#". A link shown as an
example in an indented block is checked like any other; use ``` around it.
Exit code: 0 if nothing was found, 1 if something was.
Python 3.9 or newer, no other packages.
"""
import datetime as dt
import os
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

sys.dont_write_bytecode = True  # leave no extra files in the notes folder
import decision_log

ROOT = Path(__file__).resolve().parent.parent
NOTE_FOLDERS = ("projects", "areas", "resources", "archive")
TYPES = ("source", "concept", "thought", "index", "project", "area")
OWNERS = ("me", "assistant")
PROJECT_DAYS = 30

CODE = re.compile(r"^(```|~~~).*?^\1[^\n]*$|<!--.*?-->|``[^\n]*?``|`[^`\n]*`", re.M | re.S)
LINK_TITLE = re.compile(r"\s+(\"[^\"]*\"|'[^']*'|\([^()]*\))\s*$")
REFERENCE = re.compile(r"^ {0,3}\[(?!\^)[^\]]+\]:\s*(<[^>\n]+>|\S+)", re.M)


def links(text):
    """Yield the address of every link in the text."""
    for start in re.finditer(r"\]\(", text):
        depth, rest = 1, text[start.end():].split("\n", 1)[0]
        for position, sign in enumerate(rest):
            depth += (sign == "(") - (sign == ")")
            if depth == 0:
                yield LINK_TITLE.sub("", rest[:position]).strip()
                break
    for match in REFERENCE.finditer(text):
        yield match.group(1)


def same(path):
    """One spelling for paths whose accents are stored in different ways."""
    return unicodedata.normalize("NFC", str(path).replace(os.sep, "/"))


def header(text):
    """Return the header fields as a dictionary, or None if there is no header."""
    match = re.match(r"---\n(.*?)\n---[ \t]*(\n|$)", text, re.S)
    if not match:
        return None
    rows = (re.sub(r"\s+#.*", "", row) for row in match.group(1).splitlines())  # drop remarks
    pairs = (row.split(":", 1) for row in rows if ":" in row)
    return {key.strip(): value.strip().strip("'\"") for key, value in pairs}


def check(root=ROOT, today=None):
    today = today or dt.date.today()
    found = defaultdict(list)
    is_date = decision_log.is_date

    everything = {"."}  # every file and folder, as a path from the root
    for folder, folders, files in os.walk(root):
        folders[:] = [f for f in folders if not f.startswith(".") and f != "__pycache__"]
        everything.update(same(os.path.relpath(os.path.join(folder, x), root)) for x in folders + files)

    texts = {}
    paths = sorted(root.glob("*"))
    paths += [p for f in NOTE_FOLDERS for p in sorted((root / f).rglob("*"))]
    paths = [p for p in paths if p.suffix.lower() == ".md"]
    for path in paths:
        if path.is_file():
            name = same(path.relative_to(root))
            try:
                texts[name] = path.read_text(encoding="utf-8-sig")
            except (UnicodeDecodeError, OSError):
                found["Cannot be read (save the file as UTF-8 text)"].append(name)
    notes = [name for name in texts if "/" in name]

    leads_to = defaultdict(set)
    for name, text in texts.items():
        text = CODE.sub("", text)
        for wiki in re.findall(r"\[\[[^\[\]\n]+\]\]", text):
            found["Broken links"].append(f"{name}: {wiki} (write it as [text](file.md))")
        for address in links(text):
            bracketed = address.startswith("<") and address.endswith(">")
            target = address[1:-1] if bracketed else address
            if not target or target.startswith("#") or re.match(r"[a-zA-Z][\w+.-]+:", target):
                continue  # a place on the same page, or a web address
            target = unquote(re.split(r"[#?]", target)[0])
            goal = same(os.path.normpath(os.path.join(os.path.dirname(name), target)))
            if target.startswith("/") or goal.startswith("..") or goal not in everything:
                found["Broken links"].append(f"{name}: {address}")
            elif " " in address and not bracketed:
                found["Broken links"].append(f"{name}: {address} (contains a space: write <{address}>)")
            else:
                leads_to[name].add(goal)

    reached, queue = set(), ["home.md"]
    while queue:
        name = queue.pop()
        if name not in reached:
            reached.add(name)
            queue.extend(leads_to[name])

    names = defaultdict(list)
    for name in notes:
        text = texts[name]
        names[name.rsplit("/", 1)[-1].lower()].append(name)
        if "{{" in CODE.sub("", text):
            found["Placeholders not filled in"].append(name)
        if name not in reached:
            found["Cannot be reached from home.md"].append(name)
        if not re.search(r"^## Related\s*$", text, re.M):
            found["No heading ## Related"].append(name)
        fields = header(text)
        if fields is None:
            found["Header faults"].append(f"{name}: no header")
            continue
        for key, allowed in (("type", TYPES), ("owner", OWNERS)):
            if fields.get(key) not in allowed:
                found["Header faults"].append(f"{name}: {key} should be one of {', '.join(allowed)}")
        for key in ("created", "updated"):
            if not is_date(fields.get(key, "")):
                found["Header faults"].append(f"{name}: {key} should be a date, YYYY-MM-DD")
        if "tags" not in fields:
            found["Header faults"].append(f"{name}: tags is missing")
        if name.startswith("projects/") and is_date(fields.get("updated", "")):
            age = (today - dt.date.fromisoformat(fields["updated"])).days
            if age > PROJECT_DAYS:
                found[f"Projects not updated for {PROJECT_DAYS} days"].append(f"{name}: {age} days")

    for group in names.values():
        if len(group) > 1:
            found["Notes with the same name"].append(", ".join(group))
    for item in sorted((root / "inbox").rglob("*")):
        if item.is_file() and not item.name.startswith("."):
            found["Waiting in the inbox"].append(same(item.relative_to(root)))
    if "home.md" not in texts:
        found["Missing files"].append("home.md")
    if "decision-log.md" in texts:
        found["Decision-log faults"] += decision_log.faults(texts["decision-log.md"])
    else:
        found["Missing files"].append("decision-log.md")
    return len(notes), {title: rows for title, rows in found.items() if rows}


def main():
    count, found = check()
    total = sum(len(rows) for rows in found.values())
    print(f"{count} notes checked, {total} findings")
    for title, rows in found.items():
        print(f"\n{title}")
        for row in rows:
            print(f"- {row}")
    return 1 if total else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
