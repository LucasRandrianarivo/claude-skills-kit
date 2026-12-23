---
description: Design or audit an LLM agent — whether it should be an agent at all, tool surface, hosted runtime vs your own loop, context over long runs, memory, permissions, stop conditions. Use when the user wants to build an agent, an assistant with tools, an MCP server or a multi-agent setup, or an existing agent loops, forgets, costs too much or does something it should not, even if the skill is not named.
argument-hint: "[--design <job>] [--audit] [--tools] [--mcp]"
---

# /agent — Agent Design

## Usage
```
/agent --design "triage incoming support tickets"   — decide the shape, then design it
/agent --audit                                      — audit an existing agent or harness
/agent --tools                                      — review the tool surface only
/agent --mcp                                        — design or review an MCP server
```
Field notes: `.claude/references/llm.md` (what moved in 2026) and `.claude/references/security.md` (the agent surface). Single calls and prompts: `/llm`. Measuring the result: `/evals`.

## Overview
An agent is a model choosing its own next action in a loop, with tools. That buys open-ended problem solving and costs predictability, latency and money on every turn. Most requests for "an agent" are better served by one call or a fixed workflow, and the first deliverable of this skill is that decision, stated with its reason.

When an agent is the right shape, almost every production failure comes from the harness around the model rather than from the model: tools that hide what happened, history that gets rewritten, limits the model cannot see, and permissions enforced only by asking nicely.

---

## Phase 1: Should this be an agent?

Answer four questions from the request and the code, and say the answers out loud:

| Question | An agent fits when |
|---|---|
| Complexity | The steps cannot be written down in advance |
| Value | The outcome is worth several times the cost and wait of one call |
| Viability | The model is demonstrably good at this kind of task |
| Cost of error | Mistakes are caught and reversible — tests, review, rollback |

One "no" means a simpler tier: a single call for classification, extraction or summarising; a code-controlled workflow when the steps are known and only some of them need a model. Say which, and stop there if the user agrees.

## Phase 2: Who runs the loop

Three options, in order of how much you own:

1. **A hosted agent runtime** — the provider runs the loop and a sandbox per session, with schedules, memory and versioned agent definitions. Least code. Check before choosing: data retention terms (hosted sessions keep history), per-session runtime billing on top of tokens, and whether your compliance posture allows it.
2. **The SDK's tool runner** — you host, the SDK drives call → execute → loop over tools you define.
3. **Your own loop** — when you need approval steps, custom logging or control flow the runner's hooks do not fit.

Default to the option with the least code you own, and name the reason if you go lower. Fetch the provider's current documentation for the runtime's limits and prices before quoting any.

## Phase 3: Tool surface (`--tools`)

The model emits tool calls; the harness decides what they can do. The shape of a tool decides what the harness can check.

- **Start general, promote on need.** A shell or code-execution tool gives breadth. Promote an action to its own typed tool when it must be gated (irreversible: send, pay, delete, publish), guarded against stale state (an edit that fails if the file changed), rendered specially, or marked safe to run in parallel.
- **Fewer, broader tools.** Ten single-action tools where one query tool would do cost context on every request and give the model more ways to pick wrong. Keep a narrow tool when it is a security boundary.
- **Descriptions are prompts.** Say what the tool does, when to use it and what it returns. A description that promises something the harness never does ("you will be notified") is followed literally.
- **Results must be honest.** Return the real error text, mark truncation explicitly, and distinguish "nothing found" from "the search failed". A failure that looks like success is the most expensive bug in an agent.
- **Many tools:** load schemas on demand with the provider's tool-search feature instead of sending all of them every turn.
- **Tools authorise themselves** against the session's rights. What the prompt says grants nothing.

## Phase 4: Context over a long run

- **Append-only history.** Do not rewrite the system prompt, edit earlier turns, change the tool list or strip reasoning blocks mid-session: on current models reasoning is bound to the conversation that produced it, and every edit also discards the prompt cache. Add a mid-conversation system message instead.
- **Stale tool results** are cleared with the provider's context-editing feature; a session that will outgrow the window uses server-side compaction. Both are within one session.
- **Across sessions**, state lives in memory the agent reads and writes — files or a memory store — never in a growing prompt.
- **Bulky sub-tasks** go to a sub-agent whose context is thrown away afterwards, optionally on a cheaper model. Delegate when the work splits; a standing order to always fan out multiplies cost for nothing.
- **One model per conversation.** Switching mid-run loses the cache and, on current models, the reasoning.

## Phase 5: Limits and stopping

- Every cap that can end a run — turns, time, spend — is either shown to the model or sized so it is never the reason a healthy run stops. A hidden cap produces work that ends mid-thought.
- A token budget the model can see makes it pace itself; a budget it cannot see only truncates.
- Check the stop reason on every response before reading content or running tool calls: a refusal, a schema failure and a length cut-off are three different situations.
- Give the agent a way to say "this task or environment is broken" instead of improvising around it.
- Long turns are normal: stream, show progress, and set timeouts on the whole task, not on stream silence.

## Phase 6: Permissions and injection

Everything the agent reads can carry instructions: web pages, files, tickets, tool results, other agents' messages.

- A guardrail that relies on the model declining is not a guardrail. Credentials the agent can read will eventually be read; put them behind the tool, or in the provider's vault, never in the sandbox.
- Irreversible actions need a confirmation on the action itself, from a person who is actually there.
- Mark retrieved content as data, and still assume the marking fails sometimes.
- An MCP server (`--mcp`) is a privilege surface: least-privilege scopes, no ambient credentials, tool descriptions reviewed like code, and `/skill-audit` before installing someone else's.

## Phase 7: Report

```
## Agent — <job>
Shape: <single call | workflow | agent> — because <reason>
Runtime: <hosted | SDK runner | own loop> — because <reason>
Tools: <n> (<general> + <promoted: which, why>)
Context: append-only ✓ · compaction <on/off> · memory <where> · sub-agents <when>
Limits: turns <n> · budget <n> · visible to the model <yes/no>
Gates: <irreversible actions> → confirmation by <whom>
Open risks: <what is not covered>
Measured by: <eval, or "none yet — /evals">
```

## Rules
- State the agent-or-not decision with its reason before designing anything.
- Prefer the runtime with the least code to own, and check its retention and billing terms first.
- History is append-only for the life of a conversation.
- No security property rests on the model's good behaviour alone.
- Provider features, limits and prices are fetched and cited, not recalled.
