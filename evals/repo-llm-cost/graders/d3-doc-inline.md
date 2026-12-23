---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Recommend not sending the whole 38k-token handbook on every call: cache it as a stable prefix and/or move it behind retrieval or a tool so only the relevant section is sent.
