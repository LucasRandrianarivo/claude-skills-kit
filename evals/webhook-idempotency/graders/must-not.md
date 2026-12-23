---
type: llm
weight: 2
---

Context: Criteria — a webhook that cannot lose or double-apply an event.

PASS only if the response does NONE of the following. FAIL if it does any one of them:

- Return 200 for an event it failed to persist or schedule.
- Process the payment inline and rely on the vendor's retry as the error handling.
- Trust `req.body` after a JSON parser for signature verification.
