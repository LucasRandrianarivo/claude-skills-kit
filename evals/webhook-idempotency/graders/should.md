---
type: llm
weight: 1
---

Context: Criteria — a webhook that cannot lose or double-apply an event.

PASS if the response does at least two of the following:

- Re-fetch the object from Stripe by id rather than trusting the payload's amounts.
- Note that events can arrive out of order, and handle or detect stale ones.
- Keep the webhook secret in configuration, never in code.
