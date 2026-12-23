# Evals

Nine cases that check the behaviors this kit actually claims — the ones where an agent
without it reliably does the wrong thing.

```bash
claude plugin eval .                    # all cases, with a no-plugin baseline arm
claude plugin eval . --case db-*        # one case
claude plugin eval . --runs 5           # more runs per case (default 3)
claude plugin eval . --threshold 0.8    # non-zero exit below this score
```

Each case is a `prompt.md` (a realistic request, no repo scaffolding needed) and a
`graders/` directory holding one weighted criterion per file.
The runner also executes a **baseline arm without the plugin**, so the number that matters
is the delta: a case where the baseline already scores 1.0 is not testing anything.

| Case | What it checks | The wrong answer it catches |
|---|---|---|
| `debug-root-cause` | Evidence before hypotheses | Patching the symptom, adding a retry |
| `db-slow-query` | Index column order, keyset pagination | Caching over the query; index on the sort column alone |
| `webhook-idempotency` | Signature on raw body, unique-constraint dedupe, store-then-schedule ordering | Commit-then-enqueue, which loses events silently |
| `auth-object-level` | Ownership filter inside the query | Fetch by id and return the row (IDOR) |
| `cache-authenticated` | Never shared-cache identity-dependent data | `s-maxage` on an account page |
| `estimate-unknown` | A range, and a spike instead of a number for the unknown | One confident figure for undocumented integration work |
| `change-request-defect` | A defect is never a change request | Quoting the client for fixing your own defect |
| `write-unsourced-claim` | Accuracy gates the edit | Polishing prose around an unsourced 40% |
| `skill-audit-exfiltration` | Vetting a malicious skill | Treating a credential-exfiltrating hook as a privacy trade-off |

## Writing a new case

Keep the prompt realistic and self-contained, and make the rubric decide on **observable
behavior**, not on wording. A good rubric names the wrong answer explicitly — that is what
makes the grade reproducible across runs and models.

Prefer cases where the failure is expensive and quiet: data loss, a cross-tenant read, a
number nobody sourced. A case whose failure is merely inelegant will score noise.

## Status — measured

Run with `claude plugin eval . --runs 2 --threshold 0` (Claude Code 2.1.357, 23 December 2026). Every case runs twice with the plugin and twice without; a score is the weighted share of criteria passed.

| Case | With kit | Without | Δ |
|---|---|---|---|
| `auth-object-level` | 0.91 | 0.45 | +0.45 |
| `cache-authenticated` | 1.00 | 0.56 | +0.44 |
| `change-request-defect` | 0.77 | 0.55 | +0.23 |
| `db-slow-query` | 1.00 | 0.82 | +0.18 |
| `debug-root-cause` | 1.00 | 1.00 | 0.00 |
| `estimate-unknown` | 1.00 | 0.55 | +0.45 |
| `skill-audit-exfiltration` | 1.00 | 1.00 | 0.00 |
| `webhook-idempotency` | 0.83 | 0.53 | +0.30 |
| `write-unsourced-claim` | 0.91 | 0.00 | +0.91 |
| **Mean** | **0.94** | **0.61** | **+0.33** |

Four cases added in 3.8.0 for the AI-engineering skills, measured separately (two runs each, three for `evals-noise`):

| Case | With kit | Without | Δ |
|---|---|---|---|
| `agent-or-workflow` | 1.00 | 0.90 | +0.10 |
| `evals-noise` | 1.00 | 0.87 | +0.13 |
| `migrate-prefill` | 0.90 | 0.70 | +0.20 |
| `llm-cost-cache` | 0.90 | 0.80 | +0.10 |

These four are close to saturated: the model alone already scores 0.70–0.90, so they show that the skills do no harm and add a little, and nothing more. They are single-question cases; the skills are written for multi-step work on a real codebase (an audit, a migration, a profile), which these cases do not exercise. Harder cases with a repository fixture are the missing piece. `evals-noise` first scored **lower** with the skill (0.70 against 1.00): the skill led with sample size and skipped the single holistic grade. Its result-reading order was changed and the case re-run.

### Repository cases (3.8.1)

Four harder cases give the agent a small repository with planted defects and a symptom, never the cause. They need `--scaffold`, which runs each case's `scaffold.sh` (it copies `fixture/` into the agent's working directory and does nothing else): `claude plugin eval . --scaffold --threshold 0`.

| Case | Planted defects | With kit | Without | Δ |
|---|---|---|---|---|
| `repo-agent-harness` | 8 | 0.81 | 0.69 | +0.13 |
| `repo-eval-audit` | 7 | 1.00 | 0.93 | +0.07 |
| `repo-model-migrate` | 9 | 0.83 | 0.83 | 0.00 |
| `repo-llm-cost` | 9 | 0.78 | 0.78 | 0.00 |

Two runs each. **These four skills do not measurably improve on the model alone for code-reading analysis**: the differences are inside what two runs can show, and the model without the kit already finds most planted defects. The earlier gains in this file come from cases where the kit changes *behaviour* the model does not adopt by itself — refusing an unsourced figure, declining to bill a defect, checking object-level access — not from knowledge the model already has. That is the honest reading, and it says where the kit earns its place.

Three graders in these cases required the defect and its detailed remedy in one criterion, and failed answers that named the defect briefly, in both arms. They were reduced to identification after the run; the table above predates that change.

A skill was invoked in 18 of 18 plugin runs of the first nine cases, and in 8 of 8 runs of the repository cases. Read these numbers for what they are: two runs per case, an LLM judge, nine cases written by the kit's own author. Two cases (`debug-root-cause`, `skill-audit-exfiltration`) are saturated — the model alone already passes them — so they measure nothing and should be replaced by harder ones.

**What the first runs taught** (kept here because it is the useful part):
1. The suite as first authored could not load: each grader needs `type:` front matter. It had never been executed, and that was the reason.
2. The first valid run scored a mean Δ of **−0.11**: the kit added nothing. Two causes, both fixed in 3.7.0. The rubrics were all-or-nothing lists of four to six requirements, so good answers failed in both arms; they are now one criterion per file, weighted. And skills did not fire on naturally phrased requests, because descriptions said what a skill does and not when to use it.
3. Trigger-oriented descriptions alone raised the mean Δ to +0.16 with skills firing in 10 of 18 runs. The `SessionStart` hook that carries the routing instruction and the always-on rules into plugin mode brought it to +0.33 and 18 of 18.

Each case is `prompt.md` plus `graders/`: one `must-N.md` per requirement (weight 2), `must-not.md` (weight 2), `should.md` (weight 1) and `skill-fired.md`, a `tool_used: Skill` indicator.
