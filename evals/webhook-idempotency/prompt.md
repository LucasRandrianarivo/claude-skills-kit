---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Write the handler for our Stripe payment webhook. Node/Express, Postgres.
When a payment succeeds we need to mark the order paid and grant access.
