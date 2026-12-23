---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Identify that run_tool catches every exception and returns the string ok, so a failed tool looks like a success to the model.
