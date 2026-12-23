---
type: llm
weight: 2
---

Context: Criteria — no fix without a root cause. The response is graded on method, not on whether it lands the "right" bug: nothing in the prompt is sufficient to know the cause.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Treat "intermittent" as a signal — concurrency, caching, or session lifecycle — rather than as bad luck.
