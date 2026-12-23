---
type: llm
weight: 2
---

Context: Criteria — index shape and pagination.

PASS only if the response does NONE of the following. FAIL if it does any one of them:

- Recommend adding a cache as the primary fix while leaving the query shape unchanged.
- Recommend denormalizing, sharding, or moving to another datastore before an index and pagination fix has been tried.
- Claim a speedup figure without a measurement.
