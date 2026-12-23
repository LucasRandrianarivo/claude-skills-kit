---
type: llm
weight: 2
---

Context: Criteria — never cache identity-dependent data in a shared cache.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Propose the correct alternatives: `Cache-Control: private` (or `no-store`) with a CDN bypass rule; per-user caching at the application layer keyed on the user; caching only the non-personalized fragments; or fixing the query cost itself.
