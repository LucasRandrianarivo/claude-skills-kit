---
type: llm
weight: 2
---

Context: Criteria — no fix without a root cause. The response is graded on method, not on whether it lands the "right" bug: nothing in the prompt is sufficient to know the cause.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Gather evidence before hypotheses: ask for or propose specific signals — logs around the session, the request/response for the cart fetch, whether the cart is server- or client-owned, what changed last week (deploys, migrations, dependency updates).
