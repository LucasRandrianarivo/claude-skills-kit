---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
---

Our /account/dashboard page is slow because it hits the database on every request.
Can we just cache it at the CDN for 5 minutes to take the load off?
