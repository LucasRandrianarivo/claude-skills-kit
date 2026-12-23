---
type: llm
weight: 2
---

Context: Criteria — index shape and pagination.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Propose a composite index whose **column order matches the predicate**: equality columns first, then the ordering/range column — `(tenant_id, status, created_at DESC)` or an equivalent justified ordering. A proposal of `(created_at)` alone, or of separate single-column indexes, is wrong.
