---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Identify that the system prompt starts with a per-request uuid and timestamp (and user details) placed before the large policy text, which prevents prompt caching of the 38k-token handbook on every call.
