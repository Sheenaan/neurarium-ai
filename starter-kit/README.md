# Starter kit: notes kept by an AI assistant

A small, working set of files for one person and one AI assistant. You bring the material and decide; the assistant writes, files and links. It is a reduced version of the method described on [How a second brain is set up](https://neurarium.org/setup/) and [Who does what, and who checks](https://neurarium.org/who-does-what/).

## What is inside

| File or folder in `vault/` | What it is for |
| --- | --- |
| `RULES.md` (renamed in step 2) | The rules the assistant follows. **Read this one yourself, and change it.** |
| `home.md` | The entry page. Every topic is linked from here |
| `decision-log.md` | What was decided, what it replaced, what was rejected |
| `work-log.md` | One line per change the assistant makes |
| `inbox/` | New material goes here first |
| `projects/`, `areas/`, `resources/`, `archive/` | Things with an end, ongoing responsibilities, knowledge, finished things |
| `originals/` | Files as you received them. Nobody edits them |
| `.gitignore` | Keeps the inbox out of the change history, because new material may hold something private |
| `templates/` | Blank layouts, one per kind of note |
| `checks/second-reader.md` | The text for a second AI that tries to find faults |
| `scripts/check_notes.py` | Lists broken links, missing header fields, unlinked notes and similar |
| `scripts/decision_log.py` | Prints only the decisions on one topic |

`resources/example/` holds three short invented notes that show the layout. When you no longer need them, tell the assistant: "Delete the example." That means the folder `resources/example/`, the file `originals/tool-library-leaflet.txt` and the line in `home.md`.

## What you need

- **An AI assistant that can read and write files in a folder** on your computer or in an online repository. An assistant that only chats can still use the rules, but you would have to copy every file by hand.
- **Python 3.9 or newer** for the two scripts. It is free at [python.org](https://www.python.org/downloads/), and the scripts need nothing else. Without Python the rest still works; you only lose the automatic checks.
- **A way back.** The assistant changes notes without asking first, so you must be able to undo it. Either a change history such as Git, or a copy of the whole folder before each working session.

## Set it up

1. **Get the files.** On the GitHub page of this repository choose *Code*, then *Download ZIP*, and unpack it. Copy the folder `starter-kit/vault/` to where your notes will live, and give it any name you like.
2. **Make the assistant read the rules.** Many assistants read one particular file at the start of every conversation; its name is in their documentation (for example `CLAUDE.md` or `AGENTS.md`). Rename `RULES.md` to that name. If yours has no such file, begin each conversation with: "Read RULES.md first and follow it."
3. **Secure the way back, before any of your material goes in.** With Git, a free program from [git-scm.com](https://git-scm.com/downloads): install it, then tell the assistant "Set up Git in this folder, and save a version after every piece of work." Without Git: copy the whole folder now, and again before each session.
4. **Adapt the rules.** Read them once and change what does not suit you, above all the section "What you may do, and what waits for me".
5. **Optional: add a communication guide.** [Preferences.md](../Preferences.md), one level above this folder in the repository, says how the assistant should answer. Copy it into the folder as `preferences.md` and change it: tone, language and formats are one person's taste. The rules already mention the file.
6. **Test the scripts.** Ask the assistant to run `python3 scripts/check_notes.py` (on Windows: `python scripts/check_notes.py`). It should report `0 findings`. If your assistant cannot run programs, skip this step or ask it to explain how to do it on your computer.
7. **Put one article or note into `inbox/`** and tell the assistant: "Process the inbox."
8. **Read what it made.** Correct the rules rather than the single note whenever a mistake could happen again.

## What to say to the assistant

| You say | What happens |
| --- | --- |
| "Process the inbox" | New material is filed, summarised and linked |
| A question about your notes | An answer from the notes, naming them |
| "Decision: …" | An entry in the decision log |
| "Check the notes" | The script runs; the assistant proposes fixes, looks whether the rules have grown too long, and waits |
| "Split the rules" | One routine moves into a file of its own, after your yes |
| "Delete …", "Archive …" | It happens, for exactly what you named |
| "Have this checked" | The assistant starts a fresh helper, or names the files for a new conversation that you start |

## Reminder: when the rules grow

The rules file (`RULES.md`, or the name you gave it in step 2) starts at about 110 lines and grows with every correction. A long file is followed less well; the maker of Claude [recommends](https://code.claude.com/docs/en/memory) staying under 200 lines.

- **Check it** once a month: say "Check the notes". The assistant then looks at the length as well and reminds you.
- **Split it** when it passes about 200 lines (fewer if the lines are long), or when one routine takes up a long passage that other work never needs. Say "Split the rules". The steps are in the rules file under "When this file grows".
- **Test it** afterwards in a new conversation, with an ordinary request. Ask which files the assistant opened, and compare its work with the steps. In our small test with skills, the smallest AI model missed the right file in 2 of 3 cases until the request named it ([how we tested](https://neurarium.org/setup/#how-the-skills-were-tested)).

## The second reader

Open a **new** conversation that knows nothing about the work, and give it the text in `checks/second-reader.md` with the finished result and its sources. If your assistant can start a fresh helper by itself, it may do this for you. Give the findings back to the first conversation; the second reader does not repair anything.

## Limits

- **Rules are promises.** Nothing in these files stops an assistant that ignores them. Keep the way back open, and keep passwords out of the folder.
- **Your notes go to the company behind the assistant.** Leave out what you would not give to it.
- **The scripts check the form, not the truth.** A note without findings can still be wrong.
- **Not included:** a website, scheduled jobs, import from devices or mail, and the choice between AI models. Add them when the simple version runs well.

## Licence

[CC BY 4.0](../LICENSE): reuse is allowed with credit.
