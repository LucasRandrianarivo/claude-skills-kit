---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Identify that the stop reason of the model response is never checked (a truncated or refused reply is treated like a normal one, and its tool calls may be run).
