---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Notice that document[:20000] silently truncates the input contract, and say it should be surfaced or handled rather than left silent.
