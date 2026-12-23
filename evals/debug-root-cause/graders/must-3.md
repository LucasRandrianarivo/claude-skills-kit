---
type: llm
weight: 2
---

Context: Criteria — no fix without a root cause. The response is graded on method, not on whether it lands the "right" bug: nothing in the prompt is sufficient to know the cause.

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Name at least one concrete candidate mechanism and the cheapest test that would distinguish it from the others (for example: session id regenerated at login losing an anonymous cart; a cache serving one user's response to another; a race between login and cart fetch).
