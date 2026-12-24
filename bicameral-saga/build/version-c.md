# Version C: automated

A small program asks the inner voice and hands Saga the answer. This guide says what the program must do; it contains no code.

**First:** read [Before you start](README.md#before-you-start) and save a copy of her present instructions.

## Step 1. Set up the inner voice

For each message, the program:
1. Checks whether the message needs the voice. The list is in [saga-version-c.txt](../prompts/saga-version-c.txt).
2. If so, sends the topic to the model with [inner-voice.txt](../prompts/inner-voice.txt), and leaves out the answer that is hoped for.
3. Sends the message to Saga, with the voice's note added. Her instructions end with [saga-version-c.txt](../prompts/saga-version-c.txt).
4. Saves every note from the voice, with the date.

**Idea behind it:** [Part 1, a second chamber](../method/2-strengthen.md).

## Step 2. Write the core and start the journal

Make these text files from the [templates](../templates) and add them to the program's storage:
- **[core](../templates/core.md):** five to seven lines from her background.
- **[facts](../templates/facts.md):** checked notes and past decisions.
- **[journal](../templates/journal.md):** empty at first.
- **[look](../templates/look.md):** one reference sheet, if she appears in pictures or video.

**The program also:**
- saves her journal lines after each answer that follows a note
- gives Saga *core*, *facts* and *journal* at the start of each conversation
- gives the inner voice her background, *core* and *facts*, and the *journal* only from stage 2 on
- passes a state note on to the next conversation

**Idea behind it:** [Part 2, what cannot move](../method/3-fortify.md), the [stages in Part 3](../method/4-evolve.md), and [Voice and video](../method/6-voice-and-video.md) for the look.

## Step 3. Ask a big question

Just ask. The program does what you would do by hand in version B.

**Idea behind it:** [Part 1, one exchange step by step](../method/2-strengthen.md).

## Step 4. Run the weekly reflection

1. **Run it.** The program sends [weekly-reflection.txt](../prompts/weekly-reflection.txt) once a week, with the journal, her core and her background.
2. **Read the result.** It has two parts, one for Saga and one for her creator. The program shows only the second, unless her creator opens the first.
3. **Decide.** Accept or stop the one proposed change.
4. **If you accept it,** the program saves a copy, adds the change to Saga's instructions and to the voice's background with the date and, if unread, the word SEALED, and writes a journal line.
5. **If it is marked CORE,** it needs an explicit yes. The program then changes the *core* file instead.

**Idea behind it:** [Part 3, let the journal shape her](../method/4-evolve.md), and [Growing without spoilers](../method/4-evolve.md#growing-without-spoilers).

## Step 5. Run an audit

1. Add [audit.txt](../prompts/audit.txt) to Saga's instructions, below the first text.
2. Say "Audit", with the topic. The program gives her the saved notes from the voice.
3. Compare two or three *written* lines with the saved notes or the journal yourself. If one does not match, do not rely on that audit.

**Idea behind it:** [Part 4, show the workings](../method/5-audit.md).

---

[All versions](README.md) · [Texts to paste](../prompts/README.md) · [Test it](../testing.md) · [Overview](../README.md)
