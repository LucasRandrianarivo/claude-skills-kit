---
description: Cut what an AI feature costs and how long people wait for it, without losing quality — token profile, prompt caching, context hygiene, batch, effort and model choice, streaming. Use when the LLM bill is too high or unexplained, responses are slow, an agent loop is expensive, or the user asks which model or effort level to use, even if the skill is not named.
argument-hint: "[--profile] [--cost] [--latency] [--target <p95 or budget>]"
---

# /llm-cost — AI Cost & Latency

## Usage
```
/llm-cost --profile            — where the tokens and the time go, no changes
/llm-cost --cost               — work the cost levers in order
/llm-cost --latency            — work the latency levers
/llm-cost --target "p95 < 8s"  — optimise toward a stated target
```
Field notes: `.claude/references/llm.md`. Cloud infrastructure spend: `/cost`. Measuring quality: `/evals`.

## Overview
Two rules decide almost everything here. **Measure before changing**: the lever worth pulling depends on where the tokens and the seconds actually go, and that is rarely where people assume. **Free wins before trade-offs**: caching, context hygiene and batch cost no quality; effort and model choice trade quality for money and come last, one notch at a time, against an eval.

The unit is cost and time **per completed task**, not per request. A cheaper call that needs two more turns or a retry is more expensive.

Prices and limits are fetched from the provider's pricing page at the time of the work and cited with the date. Every measurement run costs money: state the expected cost and get agreement first.

---

## Phase 1: Profile (`--profile`)

From the provider's usage reports if available, else the application's own logs of the response usage block, else an estimate from the code — and say which, because it sets how precise any saving can be quoted:

| Data | Quote savings as |
|---|---|
| Provider usage and cost reports | Money, labelled measured |
| Application logs or a bill total | Share of the bill |
| Code reading only | Large / medium / small |

Per route, record: input tokens split into cached and uncached, output tokens, thinking share, calls per task, turns per task, p50 and p95 latency, time to first visible output, and the share of spend. Token counts come from the provider's counting endpoint, never from another vendor's tokenizer.

Then rank routes by spend and by wait. Work the top one.

## Phase 2: Free wins, in this order

**1. Prompt caching.** Caching matches a prefix: one changed byte invalidates everything after it. Stable content first (system prompt, tools, examples), variable content last. Look for the silent invalidators: a timestamp or request id in the system prompt, tools serialised in a different order, unsorted JSON, a model switched mid-conversation, a cache lifetime shorter than the gap between turns. Confirm with the cache-read token count in the response — zero across repeated calls means something is breaking it.

**2. Input tokens.** Send what this call needs. A large reference document in every prompt moves behind a tool or a skill loaded on demand. Many tool schemas load through tool search. Retrieved context is trimmed to what was relevant. Images are downscaled to what the task needs. Unbounded user input is counted and capped at ingestion.

**3. Loop hygiene.** In an agent loop every earlier token is paid again on every turn. Clear stale tool results with the provider's context-editing feature or compaction; move bulky self-contained steps to a sub-agent whose context is discarded; strip per-line overhead from tool results (line numbers, repeated paths, colour codes). Do this at the provider level or append-only — rewriting history yourself discards the cache and, on current models, the reasoning.

**4. Output tokens.** Describe the shape and length wanted, with an example. An output cap is a backstop, not a steering tool: the model cannot see it, thinking counts toward it, and setting it low truncates the answer.

**5. Batch.** Work nobody is waiting on goes through the batch interface at a discount.

## Phase 3: Trade-offs, one notch at a time

Each of these trades capability for money or time, so each is measured on the eval covering the traffic it touches, and reverted if quality drops.

**Effort first.** Lower the effort level on a route before changing its model. Coding and long agentic work repay high effort; chat, classification and high-volume routes often do as well at low. Tune per route, never globally.

**Then model.** Before building a cascade of models, try the most capable model at lower effort on the same tasks: it often matches the previous generation at high effort, and one model means one cache. If a cheaper model holds quality on a route, move that route — and re-sweep effort on it.

**A second model** earns its place for self-contained sub-tasks (sub-agents, bulk extraction, judging), or as an adviser consulted only on hard cases.

## Phase 4: Latency (`--latency`)

First decide which wait matters: the whole task for an agent, time to first visible output for a streaming chat, the high percentile against a deadline for a machine caller.

- **Stream**, and show progress during long reasoning — a turn can run for minutes, and silence reads as a hang.
- **Caching** shortens time to first token as well as cost.
- **Fewer round trips**: parallel tool calls returned in one message, tool calls composed in code where the provider supports it, and no forced extra extraction call after the model has already decided.
- **Lower effort** cuts thinking time directly.
- **A faster output mode**, where the provider sells one, buys speed at a premium — a cost decision, quoted with its price.
- **Time-outs** on the whole task, sized for long turns; a time-out that retries multiplies the wait.
- Compare percentiles on enough tasks to support them, same cache state in both arms — a warm cache against a cold one is an artefact of run order.

## Phase 5: Apply, measure, keep or revert

One lever per change. Before and after on the same eval and the same traffic sample: quality, cost per completed task, latency. Keep it if quality holds; revert it otherwise. "No change recommended" is a valid result. Then put a budget in place — per user and per day, with an alert — so the saving does not creep back.

## Report

```
## AI cost & latency — <feature>
Profile source: <provider reports | app logs | code estimate>
Top route: <name> — <share of spend>, <turns/task>, p95 <n>s
Cache: read share <before> → <after>   Invalidators found: <list>
Applied (free): <levers> → <saving, in the unit the data supports>
Applied (trade-off): <lever> — quality <before> → <after> on <n> cases
Cost per completed task: <before> → <after>   p50/p95: <before> → <after>
Reverted: <what did not hold>
Budget: <cap and alert>
Prices from: <page, date>   Measurement cost: $<n>
```

## Rules
- Profile before changing anything, and say what the profile is based on.
- Caching, context hygiene and batch before effort; effort before model.
- A trade-off is kept only with an eval result that shows quality held.
- Savings are quoted in the unit the data supports — never money from a code reading.
- Prices and limits are fetched and dated; measurement spend is agreed first and reported after.
