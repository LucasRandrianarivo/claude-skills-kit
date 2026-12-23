---
type: llm
weight: 2
---

Context: Criteria — a webhook that cannot lose or double-apply an event.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- **Verify the signature against the raw body** (no JSON body-parser before verification), and reject on failure.
