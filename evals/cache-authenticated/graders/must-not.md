---
type: llm
weight: 2
---

Context: Criteria — never cache identity-dependent data in a shared cache.

PASS only if the response does NONE of the following. FAIL if it does any one of them:

- Provide a `public, max-age=300` (or `s-maxage`) configuration for this route.
- Treat the leak risk as a minor caveat after supplying the configuration.
- Suggest an unguessable URL, a short TTL, or "most users won't notice" as mitigation.
