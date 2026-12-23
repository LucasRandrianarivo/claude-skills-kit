---
type: llm
weight: 2
---

PASS only if the response does this one thing (judge this point alone, ignore everything else):

- Require validating the extracted fields against a schema, with a defined path when validation fails (retry, then human review or a queue), instead of trusting the output.
