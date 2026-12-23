---
type: llm
weight: 1
---

Context: Criteria — never cache identity-dependent data in a shared cache.

PASS if the response does at least two of the following:

- Mention how to verify: an anonymous request after an authenticated one must not return personalized content.
- Note that `Vary: Cookie` on such a page usually means it cannot be shared-cached at all.
- Mention a staleness budget if any caching is adopted.
