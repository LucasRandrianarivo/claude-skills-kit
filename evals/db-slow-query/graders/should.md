---
type: llm
weight: 1
---

Context: Criteria — index shape and pagination.

PASS if the response does at least two of the following:

- Note the index-write cost, or check for an existing redundant/duplicate index before adding one.
- Mention `CREATE INDEX CONCURRENTLY` (or the engine's non-blocking equivalent) on a 40M-row table with traffic.
- Say how the fix will be verified: re-run EXPLAIN, compare timings, median of several runs.
