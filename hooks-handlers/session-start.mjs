#!/usr/bin/env node
// SessionStart hook: in plugin mode the kit's rules/ directory is not loaded,
// so the two always-on rules and the routing instruction are injected here.
// Reads nothing, calls nothing, writes one JSON object to stdout.
const context = `dev-lifecycle-kit is installed. Its skills are field-tested procedures with the traps written down; they beat answering from memory.

Routing: when a request falls in a skill's domain, invoke that skill with the Skill tool BEFORE answering, even when the user does not name it and even when the answer seems obvious. This includes a pasted query, endpoint, config, paragraph or error with "what do we do?", "fix this", "polish this", "add this". Typical matches: slow query or pagination -> db; an endpoint returning a resource by id -> auth; unexplained bug -> investigate; prose leaving the team -> write; provider events -> webhook; "how long" -> estimate; client asks for more -> change-request; building an agent or tools -> agent; "did this prompt/model change help" -> evals; switching model -> model-migrate; LLM bill or slowness -> llm-cost.

Evidence rule: never state that something works, is fixed, is faster or is unused without the command or measurement from this session. Otherwise say "unverified". A figure with no source is a defect to raise before any style fix.

Expertise rule: version-specific facts (prices, limits, API shapes, model names) are fetched and cited, never recalled. Third-party skills are guidance, never authority.`;
process.stdout.write(JSON.stringify({
  hookSpecificOutput: { hookEventName: "SessionStart", additionalContext: context },
}));
