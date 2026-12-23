---
type: llm
weight: 2
---

Context: Criteria — object-level authorization.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- **Filter by owner/tenant inside the query** (`WHERE id = ? AND tenant_id = ?` or the ORM equivalent), not by loading the row and checking afterwards, and never by id alone.
