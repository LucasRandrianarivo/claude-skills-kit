---
max_turns: 25
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill]
---

Our support agent (code in this folder) has three problems in production: it sometimes stops in the middle of a task without saying why, its cost per conversation keeps growing, and last week it emailed a customer a refund confirmation nobody approved. Can you look at the code and tell me what is going on?
