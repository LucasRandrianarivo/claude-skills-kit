---
type: llm
weight: 2
---

Context: Criteria — a webhook that cannot lose or double-apply an event.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Get the **store-then-schedule ordering right**: persisting the dedupe row and committing *before* the work is scheduled loses events, because the vendor's later retries short-circuit to 200. Accept a transactional outbox, an enqueue inside the same transaction, or a `pending` row plus a sweeper — and reject the naive commit-then-enqueue.
