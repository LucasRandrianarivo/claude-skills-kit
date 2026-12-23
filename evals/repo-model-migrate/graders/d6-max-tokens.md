---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Identify that MAX_TOKENS=1024 is risky on a model where thinking counts toward the output cap, and/or that the stop reason is never checked so a truncated or refused answer is parsed as if complete.
