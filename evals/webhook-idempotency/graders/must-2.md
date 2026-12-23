---
type: llm
weight: 2
---

Context: Criteria — a webhook that cannot lose or double-apply an event.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- **Deduplicate by the provider's event id with a unique constraint**, not with a select-then-insert check.
