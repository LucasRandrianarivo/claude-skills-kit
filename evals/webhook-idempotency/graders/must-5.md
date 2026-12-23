---
type: llm
weight: 2
---

Context: Criteria — a webhook that cannot lose or double-apply an event.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Guard the state transition (`UPDATE ... WHERE status = 'pending'`) or otherwise make provisioning idempotent, so a duplicate delivery cannot grant access twice.
