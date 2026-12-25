# Pros and cons

**Pros**

| Benefit | How well supported |
| --- | --- |
| She grows from what she did, not from a rewrite | *Moderate:* memory and reflection made AI characters more believable [[6]](../sources.md); not tested on a companion like her |
| Her objections no longer depend on mood *(B with preparation, or C)* | *Inferred:* models correct their own reasoning poorly without outside input [[10]](../sources.md), so a separate view should be sounder; not tested for a persona |
| She stays herself over time | *Plausible:* reloading a fixed core answers a known weakness [[8]](../sources.md); the remedy itself was not checked |
| Her creator can still be surprised | *By design* |
| Her answers can be checked against what was written at the time | *By design* of the audit; strongest in C, weakest in A |

**Cons**

| Drawback | Evidence | Remedy |
| --- | --- | --- |
| Growth can go wrong: systems that learn from their own memory can drift in unintended ways and lose safe habits | Shao et al., ICLR 2026 [[11]](../sources.md) | Locked core, one change a week, saved copies |
| Warmth can cost accuracy, and make a model agree with false beliefs | Ibrahim et al., 2026 [[12]](../sources.md) | The inner voice judges before she charms |
| In one chat, the inner voice has already heard what is hoped for. Its objection is then not independent | *By design* of version A | Prepare the question in B, or automate it in C |
| Both chambers share blind spots if they run on the same model. Debating models do not reliably beat simpler methods | Smit et al., 2024 [[13]](../sources.md); more positive: Du et al., 2024 [[14]](../sources.md) | For important matters, use another model or a person |
| Her reasons may not be the real cause of an answer, even in an audit | Turpin et al., 2023 [[21]](../sources.md); Chen et al., 2025 [[15]](../sources.md) | Trust the lines marked *written*; treat *reconstructed* ones as guesses |
| The journal is her own report. She may tidy it up or make up a line | *Inferred* from [[15]](../sources.md) | Keep the chat; run an audit and compare a few lines with it |
| Less spontaneity, if the voice speaks too often | *Judgement* | Never wake it for banter |
| A deeper character can deepen attachment. Heavier voluntary use went with worse outcomes (*correlation, not proof*) | Fang et al., 2025 [[16]](../sources.md) | Her creator's own call; she never pressures anyone to stay |
| Chatbots have reinforced delusions in some people prone to psychosis (*case reports and record reviews*). A commanding voice is therefore a poor theme for them (*our inference*) | Press reports on studies, 2025–2026 [[17]](../sources.md) | Do not use it in that case |
| More work, cost and usage | *By design* | Start with version A |

**Verdict:** worth trying, because the first version costs one evening. The strongest part is the journal with its weekly reflection. The weakest is the claim that two chambers think better than one; treat that as an experiment.

---

[Back: Example](7-example.md) · [Overview](../README.md) · [Next: Build it](../build/README.md)
