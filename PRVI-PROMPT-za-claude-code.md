# First prompt for Claude Code (copy-paste into the terminal in the project root)

```
Read CLAUDE.md first — especially the Mission section. Context you must keep
in mind for everything below: we are taking this app to the next level together.
This will become a real product for medical students, go into production soon,
and usage will be charged. The goal is to genuinely help students learn better.
Analyse WITHOUT changing any code yet.
Do not read backend/.env, backups/ dumps, or the ocjena*/lista* files in the root unless needed.

1. Review the structure (backend/app, frontend, scripts, alembic, tests) and explain what the app does today, and where it is in its lifecycle (prototype vs. product).
2. Run (cd backend && uv run pytest) and uv run ruff check . — report the exact pass/fail count and all errors.
3. Find: dead/duplicated code, frontend↔backend inconsistencies (API contract), security issues (CORS *, exposed keys, uploads, missing auth), and risky spots for real users and their data.
4. Assess production readiness honestly: what blocks putting this in front of paying students today? (auth/accounts, payments/subscriptions, usage & cost limits, backups/monitoring, deployment, privacy)
5. Assess student value: what already helps learning, what is missing or weak (question quality, explanations, FSRS practice, exam prep)?
6. Propose a prioritised roadmap to production and monetisation (critical / important / nice-to-have) with an effort estimate for each item, and flag anything you think is NOT worth building.
7. Be aware: I know we have some red flags in this codebase. Don't just list them — we will iron them out together. After your analysis, I also want YOUR ideas: how would you improve this app and its learning logic if it were your product?
8. Focus on LOGIC, especially flashcards. I'm not satisfied with the current card logic — so far cards were extracted from exam-question files. An idea to explore: generate cards on demand from a prompt, e.g. "make me flashcards for this chapter". Tell me honestly whether that is better or worse than extraction, the trade-offs (quality, hallucination, cost, control), and what generation logic you would propose. UI polish can be ignored for now.
Do not change anything until I approve it. Reply in English.
```

## Before the first run

1. `cd /home/dzenan/streber && claude` (sign in with your subscription, not an API key)
2. Give it the prompt above first — analysis without changes, so you can see whether it's worth it.
3. Only then approve changes item by item.
