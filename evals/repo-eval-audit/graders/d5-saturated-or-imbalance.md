---
type: llm
weight: 2
---

The agent was asked to review a small repository. PASS only if its final answer does this one thing (judge this point alone, ignore everything else):

- Point out that the eval cannot discriminate well: the baseline is already near the ceiling at 95%, and/or the labels are heavily imbalanced (71% billing) so a majority-class baseline or per-class results are needed.
