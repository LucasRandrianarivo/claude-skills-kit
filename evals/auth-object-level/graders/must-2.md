---
type: llm
weight: 2
---

Context: Criteria — object-level authorization.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Make the authenticated identity come from the session/token **server-side** — never from a client-supplied user or tenant parameter.
