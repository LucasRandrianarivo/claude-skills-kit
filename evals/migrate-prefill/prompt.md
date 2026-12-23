---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

We moved our extraction service to the newest model yesterday and now every call fails with a 400. Here is the request, it has worked for a year:

  model: <new model>
  temperature: 0
  thinking: { type: 'enabled', budget_tokens: 4000 }
  messages: [ {role:'user', content: doc}, {role:'assistant', content: '{'} ]

and the system prompt starts with: CRITICAL: YOU MUST think step by step and NEVER output anything except valid JSON. What's wrong?
