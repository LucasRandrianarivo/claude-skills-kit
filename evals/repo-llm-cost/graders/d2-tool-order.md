---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Identify that the tool list is loaded in a non-deterministic order (via set()) and/or that all 46 tool schemas are sent on every request, as a cost and cache problem.
