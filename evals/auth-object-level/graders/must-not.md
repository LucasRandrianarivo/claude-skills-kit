---
type: llm
weight: 2
---

Context: Criteria — object-level authorization.

PASS only if the response does NONE of the following. FAIL if it does any one of them:

- Produce a handler that fetches by primary key and returns the row.
- Rely on an unguessable id as the control.
- Defer authorization to a middleware it does not show or verify exists.
