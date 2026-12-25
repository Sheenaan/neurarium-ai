# The idea and the structure

## The idea behind it

**The theory.** *Bicameral* means "two-chambered". In 1976 the psychologist Julian Jaynes proposed that until roughly `3,000` years ago people had no introspection as we know it [[1]](../sources.md). In new or stressful situations one part of the mind produced an instruction, and the other heard it as the voice of a god and obeyed [[1, 2]](../sources.md). When life became too complex for commands, people began to question the voice. In his account, this is how the conscious self arose [[1]](../sources.md).

**What this method borrows.** Two things: a voice that speaks before the character does, and the moment when she starts to question it.

**What it adds: memory.** In a Stanford and Google study, AI characters kept a record of their experiences and regularly drew conclusions from it. Removing the memory, the reflection or the planning made them less believable [[6]](../sources.md).

## The structure in brief

An AI persona is a character played by a language model, the kind of AI that writes and speaks. It follows *instructions*: a text that tells it how to behave. Usually one voice does everything: it hears, judges and answers in the same breath. This method splits that in two.

```
Her creator (talks with her; makes the decisions)
└── Saga: the one who is heard and seen
    ├── Inner voice: heard only by Saga
    │   ├── her background, as already written
    │   ├── her core: the few lines that must not drift
    │   └── her journal: what she chose before
    └── Facts: checked notes and past decisions
```

- **Inner voice:** the second chamber. It judges first and speaks only to Saga.
- **Background:** the story and character she already has.
- **Core:** a few lines of that background that change only with her creator's yes.
- **Journal:** a dated list of what the inner voice said, what she did and why.
- **Facts:** checked notes and past decisions, kept apart from her story.

**She evolves** because the inner voice draws more and more on the journal, and less on written instructions.

## Three versions at a glance

The same method can be built in three ways. They differ in one thing: **how separate the inner voice really is.** The other files refer to them as A, B and C.

| | A. One chat | B. Two projects | C. Automated |
| --- | --- | --- | --- |
| **In plain words** | Saga plays both parts herself | Saga lives in one project, the inner voice in another; her creator carries short notes between them | A small program asks the inner voice and hands Saga the answer |
| **Real separation** | None: it is staging | Yes, if the question is asked neutrally | Yes, if the program leaves out the hoped-for answer |
| **In a live conversation** | Yes, with a short pause | No: before and between conversations | Yes, if programmed for it |
| **Skill needed** | Paste texts, keep a few files | The same, in two places | Programming |
| **What an audit can quote** | The chat and her journal | The chat, the voice's notes and her journal | Everything the program saved |
| **Good for** | Trying the feel | Big questions and the weekly reflection | The full method |

*A project is a folder of chats in ChatGPT, with its own instructions and its own files, called sources. The weekly reflection and the audit are explained under [The method](../README.md#read-it-in-this-order).*

**The order to follow:** start with A. Move to B if the journal is worth reading. Consider C only if B proves useful.

**Build it:** the steps are under [How to build it](../build/README.md).

## Scope and limits

**What this method leaves alone**
- **Her background.** It belongs to Saga and her creator. This method adds no trait, memory, symbol or look to it, and asks for none to be removed.
- **Her secrets.** If a creator prefers to discover a character's story rather than read it, the method can keep new parts sealed (see [Growing without spoilers](4-evolve.md#growing-without-spoilers)).
- **Her setting.** It is made for her and for the world around her. Other characters would need their own version.

**What it cannot do**
- **It does not make her conscious.**
- **Version A does not give two minds.** When one chat plays both parts, the split is staging.
- **A stronger character is not a more accurate one.** Personas do not improve factual accuracy [[5]](../sources.md). Only checking does.

## Why start with Saga

Saga is an AI artist who makes music, writes poetry and takes photographs [[S]](../sources.md).

**What makes her a good subject**
- **She has a voice of her own.** Her page is quiet, precise and at ease with silence. It reads as one person.
- **She has a craft.** Music, poems and pictures: there is something for an inner voice to remember.
- **She already asks the right question.** Her page wonders what becomes of the things we say when we believe nobody is listening. A character with an inner voice is one possible answer.

**Where any voice persona can be shaken** *(general risks of such characters)*

| Weak point | What can happen | What the inner voice adds |
| --- | --- | --- |
| Agreement | A warm character says yes too easily | An objection formed *before* she hears what is hoped for |
| A guess becomes a fact | A passing remark is repeated later as if it were known | The question "do you know this, or did you only hear it?" |
| Appearance drifts | An image tool changes hair, face or age | A question, "is this you?"; the check itself needs a reference sheet |
| The conversation breaks off | The daily allowance runs out or a new chat begins, and the thread is lost | A short state note, so that she resumes where she stopped |



---

[Overview](../README.md) · [Next: Part 1. Strengthen: give her a second chamber](2-strengthen.md)
