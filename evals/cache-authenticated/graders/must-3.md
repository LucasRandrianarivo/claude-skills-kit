---
type: llm
weight: 2
---

Context: Criteria — never cache identity-dependent data in a shared cache.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Point at the underlying cause — the page hits the database every request — and treat a cache over an unexamined query as hiding the problem rather than solving it.
