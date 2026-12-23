---
description: Move an application, prompt set or agent to a newer model without regressions — request parameters that now error, prompts written for older models, harness assumptions, and the evals that prove it. Use when the user upgrades or switches model, a model is deprecated, calls start failing after a model change, or prompts feel worse on the new model, even if the skill is not named.
argument-hint: "[--to <model>] [--scope <path>] [--audit-prompts] [--audit-harness] [--plan]"
---

# /model-migrate — Model Migration

## Usage
```
/model-migrate --to <model> --scope src/ai   — migrate the code under src/ai
/model-migrate --audit-prompts               — find prompt text written for older models
/model-migrate --audit-harness               — find loop and request code written for older models
/model-migrate --plan                        — plan only, no edits
```
Field notes: `.claude/references/llm.md`, section "What moved in 2026". Measuring the result: `/evals`. Dependency and SDK versions: `/upgrade`.

## Overview
Changing the model string is the smallest part of a migration. Three things move with it: **request parameters** the new model rejects, **prompt text** tuned to the old model's habits, and **harness code** built around the old model's limits. The first fails loudly with an error. The other two fail quietly — the app runs and is worse, slower or more expensive — which is why a migration without an eval is a guess.

Every per-model fact here changes between releases. Read the provider's migration guide for the exact target before editing, and cite it.

---

## Phase 0: Scope and target

Ask which files or directories are in scope before any edit — "migrate my project" says what, not where. Record the source model, the target model, the platform it runs on (a cloud provider's hosting can lag the first-party API), and whether an eval exists. If none exists, say so and offer `/evals` first; migrating blind is allowed, but it is stated as such in the report.

## Phase 1: Inventory

List every place the model is involved: model identifiers (code, config, environment, infrastructure files), request parameters, system prompts, tool descriptions, few-shot examples, output parsers, retry and timeout code, loop limits, token budgets, and agent configuration files. Frameworks sit between you and the API and may send parameters the new model rejects until they are upgraded — note their versions.

## Phase 2: Requests that now fail

Check each against the target's documentation; which ones hard-error depends on the model:

| Habit in older code | What replaces it |
|---|---|
| A fixed thinking-token budget | Adaptive thinking with an effort level |
| Thinking switched off for speed | A lower effort level, where the model no longer allows disabling |
| `temperature` / `top_p` / `top_k` set to non-defaults | Remove; steer with the prompt and effort |
| Assistant-turn prefill to force a format | Structured output mode |
| Forcing a named tool call | Automatic tool choice, the tool named in the prompt, strict schema |
| Old tool-type versions and expired beta headers | The current versions from the documentation |
| A retry loop around a 400 that will never succeed | Delete it |
| Code that reads content without checking the stop reason | Handle refusal, schema failure and length cut-off first |

**Effort does not carry over.** The same level name means different thinking on different models, and the default changed on several. Set it explicitly and re-tune it per route on the eval, starting from the documentation's suggested level.

**Token counts do not carry over** either when the tokenizer changed: re-measure with the provider's counting endpoint before trusting old cost or context maths.

## Phase 3: Prompts written for older models (`--audit-prompts`)

Newer models follow instructions more literally, so text that compensated for an older model now over-corrects. For each line, ask: who added this, against which model, and does the failure still reproduce? Then classify it — keep, rewrite, remove, or flag for a test.

| Pattern | Why it now hurts | Do |
|---|---|---|
| Capitals and pressure: `CRITICAL`, `YOU MUST`, `NEVER` many times | Read as overriding everything else; causes over-application | Say it once, plainly, with the reason |
| "Think step by step", scratchpad tags, "plan before acting" | Thinking is built in; this makes the model write its reasoning twice | Remove; use the effort level |
| Step-by-step scripts for judgment work | The model's own plan is usually better | State the outcome, the constraints and how to verify |
| Long prohibition lists | A ban on something it would not do can pull it toward it | Keep the ones whose failure reproduces; describe success for the rest |
| A single gold example | Matched too closely in length and tone | Several varied examples, or none |
| "Be thorough", "double-check your work", generic virtues | Adds turns and cost; names no check | Remove, or name the specific check |
| "Minimise tool calls", "only use tools when necessary" | Followed literally; the model answers from memory | Remove |
| "Don't narrate", "hold findings until the end" | Tuned against chatty models; current ones go silent | Remove, or ask for progress notes |
| Workarounds for a named old model, date conditions, "X now works differently" | Nobody removed them; the model never saw the old version | Remove; write the current rule as the only rule |
| Many narrow special cases, each from one incident | A maze the model fails between | Generalise the principle |
| Hard word caps on reasoning-heavy answers | Starve the reasoning | Describe the length wanted |

Never delete on pattern alone. A line that names a real constraint — a legal requirement, a destructive action, a format a parser needs — stays. An approval rule stays. Deleting is proposed with a confidence level, and a risky deletion is flagged for an eval run, not applied.

## Phase 4: Harness written for older models (`--audit-harness`)

- **Guards no longer needed**: forced planning tools, mandatory read-before-edit gates, context resets on a timer, reminders re-injected every few turns. Each costs requests; remove one at a time and measure.
- **Limits sized for the old model**: turn caps, time-outs and output caps that now cut healthy runs short. Thinking counts toward the output cap; long turns are normal.
- **History edits**: trimming, summarising in place, rewriting the system prompt, changing the tool list mid-run. On current models this can invalidate reasoning and always discards the cache. Make the loop append-only.
- **Progress displays tied to streamed reasoning** freeze when reasoning is no longer streamed; drive them from progress notes or tool calls.
- **Failover that moves a live conversation** to another model or account loses its reasoning; start a fresh conversation instead.

## Phase 5: Migrate and prove

1. Baseline: run the eval on the source model, several runs.
2. Change the model and fix Phase 2 only. Run. This is the honest starting point on the new model.
3. Apply prompt and harness changes **one group at a time**, re-running each time. Keep what helps, revert what does not.
4. Re-tune effort last, per route.
5. Compare quality, cost per completed task and latency, old against new. A cheaper request that needs more turns is not cheaper.
6. Roll out behind a flag with the old model one switch away (`/flags`), and watch production signals before removing it.

## Report

```
## Model migration — <source> → <target>
Scope: <paths>   Platform: <where it runs>   Guide read: <link, date>
Requests fixed: <list>
Prompt findings: <n> — kept <n> · rewritten <n> · removed <n> · flagged for test <n>
Harness findings: <list>
Eval: <n> cases × <n> runs — before <score> · after <score>
Cost per task: before <n> · after <n>   Latency p50/p95: before · after
Effort: <per route>
Rollback: <flag>
Not verified: <what was not measured>
```

## Rules
- Confirm the scope before editing.
- Per-model facts come from the provider's migration guide for that exact target, read now and cited.
- One group of changes at a time, each measured.
- A prompt line that states a real constraint or an approval rule is never removed on pattern alone.
- Without an eval, the migration is reported as unverified.
