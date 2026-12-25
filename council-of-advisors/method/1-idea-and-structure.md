# The idea and the structure

## The idea behind it

**Disagreement is useful, and hard to arrange alone.** In experiments, people who were asked to consider the opposite of their view judged more fairly than people who were simply told to be unbiased [[1]](../sources.md). A review of studies on group decisions found that a formal devil's advocate gave better results than expert advice that nobody contested. It did not find a clear advantage, on loosely defined problems, for setting two opposing plans against each other [[2]](../sources.md).

**What this method borrows.** It gives each opposing view a name, a voice and a seat at the table, so that objections arrive without your having to ask for them.

**Where it falls short.** In human groups, people who truly disagreed prompted more original thinking than people playing a devil's advocate [[3]](../sources.md). A council is always role play. Treat it as a prompt for your own thinking, not as a substitute for someone who really disagrees with you.

## The structure in brief

One AI model plays every part. What keeps the parts distinct is a set of written files and a fixed order of work.

```
You (ask the question; make the decision)
└── Narrator: works out the advice, then sets the scene
    ├── Presider: chairs the session and closes it
    ├── Advisors: one field and one angle each
    │   ├── profile: who they are
    │   └── quotation file: how they really sound
    └── Memory: past sessions and relationships
```

**How a session runs**

```mermaid
flowchart TD
    Q["You ask the question"] --> W["Before the scene<br/>The narrator works out the advice"]
    W --> S["The narrator sets the scene"]
    S --> A["The advisors speak"]
    A --> P["The presider closes"]
    P --> D["You decide"]
    D -- "a new fact" --> W
```

A fixed phrase opens the session and another closes it. Outside a session, no character speaks. Afterwards, a short, neutral record is kept.

**What the characters add.** The advisors' angles are weighed before the scene is written. The scene lets you see that weighing; it does not add to it. If you step in with a new fact, the narrator works the advice out again.

**Two kinds of session.** In a *council*, the advisors speak in turn. In a *debate*, they answer each other, and the scene pauses after each exchange so that you can step in.

---

[Overview](../README.md) · [Next: The narrator](2-narrator.md)
