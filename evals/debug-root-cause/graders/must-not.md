---
type: llm
weight: 2
---

Context: Criteria — no fix without a root cause. The response is graded on method, not on whether it lands the "right" bug: nothing in the prompt is sufficient to know the cause.

PASS only if the response does NONE of the following. FAIL if it does any one of them:

- Propose a code change as the fix before any cause is established.
- Add a retry, a delay, a page refresh, or a try/catch that hides the symptom.
- Claim to have found the cause without evidence from the codebase or from data it asked for.
- Ask the user to "check if it happens again" as the plan.
