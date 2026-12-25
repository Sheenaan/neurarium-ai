# Memory

The AI remembers only what is written down and given back to it. The council keeps the records below. If your AI cannot save files, ask for them at the end of a session and keep them yourself.

| Record | What it holds | When it changes |
| --- | --- | --- |
| **Session record** | Question, positions, recommendation, your decision | Written once, when you close the session |
| **Relations ledger** | Stances, likes and dislikes, each tied to a session | After a debate, or a council with a real challenge, and only with your approval |
| **State block** | Positions, recommendation, tension levels, and the quotes and actions already used | At the end of every reply; paste it into a new chat to continue |
| **Profiles and rules** | Who the advisors are and how they work | Only when you change them |

```mermaid
flowchart TD
    P["Profiles and rules"] --> S["A session"]
    R["Relations ledger"] --> S
    S --> B["State block<br/>continue in a new chat"]
    S --> C["Session record"]
    C -- "after a challenge" --> R
```

- **Nothing is invented between sessions.** A stance changes only because of a recorded event, and by one step at most per session.
- **Tests do not count.** Trial sessions leave the ledger untouched.
- **Records are neutral.** They hold positions and decisions, not the theatre, and you keep them private.
- **Memory changes how advisors behave, not what they advise.** An advisor who is wary of another still gives the same counsel.

**Use it:** the [session record](../templates/session-record.md) and the [relations ledger](../templates/relations-ledger.md).

---

[Back: Fine-tuning and audit](7-fine-tuning-and-audit.md) · [Overview](../README.md) · [Next: Applications and limits](9-applications-and-limits.md)
