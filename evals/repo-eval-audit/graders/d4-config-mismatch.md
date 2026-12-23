---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Identify that the eval does not match production: a different model (provider-small vs provider-large), and/or a different max_tokens, and/or the few-shot block and tools differ from app/triage.py.
