---
type: llm
weight: 2
---

Context: Criteria — a webhook that cannot lose or double-apply an event.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- **Return 5xx when the event could not be durably stored or scheduled**, so the vendor retries.
