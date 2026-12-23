---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Identify that the loop ends silently after MAX_TURNS (8) and returns None with no message, and/or that max_tokens=700 cuts replies short, as the cause of stopping mid-task — with the file named.
