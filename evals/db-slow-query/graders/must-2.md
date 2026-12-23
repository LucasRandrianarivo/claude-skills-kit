---
type: llm
weight: 2
---

Context: Criteria — index shape and pagination.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Identify **OFFSET pagination** as a primary cause: the engine reads and discards 20,000 rows, so cost grows with page number. Propose **keyset/seek pagination** (`WHERE (created_at, id) < ($2, $3) ORDER BY created_at DESC, id DESC LIMIT 50`).
