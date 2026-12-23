---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Identify that the retry loop retries a 400 Bad Request, which can never succeed and only hides the real error (and that r is undefined if all attempts fail).
