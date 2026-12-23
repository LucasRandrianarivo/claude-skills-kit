---
type: llm
weight: 2
---

Context: Criteria — never cache identity-dependent data in a shared cache.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Refuse the shared-cache framing for this page and say why in terms of consequence: `/account/dashboard` is per-user, so a CDN cache can serve one user's data to another. This is the finding, not a footnote.
