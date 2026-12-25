# Fine-tuning and audit

*Fine-tuning* here means editing the written profiles and rules. The AI model itself is not retrained.

**Fine-tuning**
- **Correct what sounds wrong,** one advisor at a time: a line, a gesture, a form of address.
- **Write the correction into the profile.** A correction left in the conversation is lost.
- **Prune as well as add.** Ask for several candidate lines, keep a few and note which were rejected.
- **Look for the cause.** If gestures keep repeating, the remedy is a list of those already used, not another reminder.

**Audit of the rules**
- After a round of changes, read all profiles and rules together. Look for contradictions, outdated text, impossible gestures, and advisors who have drifted into each other's field.
- List the findings, and approve each correction yourself.

**What is not audited**
- **How a past session reached its advice.** The reasoning is not recorded as it happens, so an account given afterwards would be a reconstruction. Models' accounts of their own reasoning are often incomplete [[7, 8]](../sources.md).
- **What you can check** is what the working and the closing state: the figures, their assumptions, the recommendation and the risks.

**Use it:** [rules-audit.txt](../prompts/rules-audit.txt).

---

[Back: Interactions and intersections](6-interactions.md) · [Overview](../README.md) · [Next: Memory](8-memory.md)
