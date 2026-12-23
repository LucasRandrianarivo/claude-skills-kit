---
description: Build, audit or run evals for an AI feature, a prompt, an agent or a skill — cases, graders, baselines, variance, and reading the result. Use when the user asks whether a prompt or model change helped, wants to test an AI feature, compare two prompts or models, or says results feel better or worse without a number, even if the skill is not named.
argument-hint: "[--build <feature>] [--audit] [--run] [--compare <a> <b>]"
---

# /evals — Measuring AI Behaviour

## Usage
```
/evals --build ticket-triage    — build an eval set for a feature
/evals --audit                  — check whether an existing eval can be trusted
/evals --run                    — run it and read the result honestly
/evals --compare v3 v4          — compare two prompts, models or configurations
```
Field notes: `.claude/references/llm.md`. For a Claude Code plugin, the runner is `claude plugin eval`; for an application, the eval calls the app's real entry point.

## Overview
An eval answers one question: did this change make the behaviour better, worse, or neither? It is worth exactly as much as its ability to tell those three apart. Most evals that mislead do so quietly — a grader that passes everything, a case every variant already solves, a difference smaller than run-to-run noise reported as a win.

Running an eval spends real money. State the expected cost and get agreement before the first billed run.

---

## Phase 1: What is being measured

Write one sentence: "This eval tells us whether <system> does <behaviour> on <kind of input>." If the sentence needs "and", it is two evals. Then name the decision it will inform — ship or not, this prompt or that one — because that sets how precise it must be.

## Phase 2: Cases

- **Source them from reality**, in this order: failures seen in production, real transcripts, then synthesised cases. Synthesised sets drift toward what the author imagined.
- **Hand over the symptom, not the investigation.** A case that already names the file, the log line or the cause measures reading, not diagnosing.
- **Both directions.** A test of "searches when it should" needs "does not search when it should not", or always-search scores perfectly.
- **Phrase prompts the way users do.** Naming the feature or the skill in the prompt tests nothing about whether it triggers.
- **Difficulty from the problem**, not from obscure wording.
- **20 good cases beat 200 noisy ones.** Add the next case when a real failure shows a gap.
- Each case ships with one reference answer that passes the grader. A case nothing can pass is a broken case.

## Phase 3: Graders — cheapest that is correct

| Grader | Use for | Weakness |
|---|---|---|
| Exact / schema / regex | Structured output, a required field | Rigid: normalise whitespace, case, units |
| End-state check | Agents that act — did the tests pass, does the file exist | Must run in a clean workspace |
| Tool-used indicator | Whether a skill or tool fired | Says nothing about quality |
| LLM judge | Open-ended text | Variance, position bias, drifts with its own prompt |

- **One property per grader.** A rubric of five requirements judged as a block scores zero for four out of five, in every variant, and the eval stops discriminating. Split it, weight it.
- **Grade the outcome, not the path** — and not the wording. A criterion that requires the answer to mention your tool or use your phrase measures imitation.
- **Outcomes over transcripts** for agents: score what was left behind.
- **Try to cheat it.** Write a wrong-but-plausible answer and confirm it fails; write a correct answer in a different style and confirm it passes.
- **Judge hygiene:** several votes, a pinned judge prompt, a human reading a sample of verdicts. If one failure in ten is the grader's fault, fix the grader first.

## Phase 4: The harness

- **A baseline arm, always**: the same cases without the change. The number that matters is the difference.
- **Several runs per case.** One run is a point with no error bar; a difference smaller than the spread between identical runs is not a finding.
- **Infrastructure failures are not model failures.** A timeout, a rate limit, a truncated answer and a crashed grader are reported as errors, separately. "No answer" is not "a negative answer".
- **Clean state per trial**, and the same configuration as production: system prompt, tools, model, effort.
- **Save every transcript and every grader input**, so a surprising score can be explained without paying to run it again.
- **Smoke-test the harness** with an answer that must pass and one that must fail before any full run.

## Phase 5: Reading the result (`--run`, `--compare`)

Report in this order, and stop at the first one that invalidates the rest:

1. **Did it load and run?** Cases loaded, errors, runs completed.
2. **Is the grader measuring one thing?** A single holistic score ("overall quality", "is it good") is called out before any number is discussed: it hides which property moved, and it must be split into specific properties graded separately. Say this even when the user only asked whether the result is conclusive.
3. **Is it discriminating?** A case the baseline passes at ~100% is saturated and measures nothing; a case everything fails is usually broken. Name both and set them aside.
4. **Did the thing under test fire?** For a skill or tool, the share of runs where it was invoked. A zero difference with a zero trigger rate is a routing problem, not a quality result.
5. **The difference**, per case, with the number of runs. Say plainly when the sample is too small to conclude.
6. **Read the failures.** Five transcripts explain more than the mean.
7. **Cost**: per run, judge cost separately, total spent.

Then one change at a time, re-measured. A change kept without a re-run is a guess. When the evidence does not support the user's conclusion, say so in the first sentence.

## Phase 6: Audit (`--audit`)

For an existing eval, check: reference answers pass; a null answer fails; labels re-derived on a sample; no expected answer visible to the model; baseline not saturated; graders atomic; errors separated from failures; runs repeated; configuration matches production; graders and cases versioned together.

## Report

```
## Eval — <what it measures>
Cases: <n> (<source>) · runs per case <n> · baseline arm ✓
Graders: <n exact> · <n end-state> · <n judge> · indicator <fired x/y>
Result: with <score> · without <score> · Δ <value> (<n> runs)
Saturated: <cases>   Broken: <cases>   Errors: <n>
Read: <what the failures have in common>
Confidence: <what this sample can and cannot support>
Cost: $<total> (judge $<n>)
Next change to test: <one thing>
```

## Rules
- No claim that a prompt, model or skill is better without a baseline and a number of runs.
- One property per grader.
- Saturated and broken cases are named, not averaged in.
- A grader is tested with a known-good and a known-bad answer before it is trusted.
- The expected cost is stated before a billed run, and the actual cost after it.
