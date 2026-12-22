# Streber — instructions for Claude Code

A study app over books (pathology): FastAPI backend + pgvector RAG
(llama-index), MCP server, frontend (vanilla HTML/CSS/JS), FSRS flashcards.

## Mission — read this first

Your job here is not only to maintain this codebase. Together with the owner,
you are taking this application to the next level: a **real, production-ready
product that medical students pay to use**, with the goal of genuinely helping
them learn. In the near future it will go to production and usage will be
charged (subscription / paid access).

Judge every suggestion against that goal:
- **Production readiness first** — security, reliability, backups, and data
  protection matter more than cleverness. User data (accounts, progress,
  flashcards) must never be lost or leaked.
- **Student value** — would a medical student actually learn faster or better
  with this? Prefer changes that improve learning outcomes (question quality,
  spaced repetition, explanations, exam preparation) over cosmetic features.
- **Monetisation** — think about what is worth paying for, how free vs. paid
  tiers could work, and what must never be paywalled so hard that it stops
  helping students. Flag anything that could block charging for the product
  (missing auth, no payment path, no usage limits/cost control).
- **Cost discipline** — LLM/embedding calls cost money per user. Prefer
  caching, deduping, and indexing once (embeddings live in Postgres) over
  repeated paid calls.
- Be honest about what blocks launch. Do not sugar-coat risks, and say
  plainly when an idea may not be worth building.
- **Known red flags are expected.** The owner knows this codebase has rough
  spots (see below). Do not stop at listing them — after the analysis,
  actively propose your own ideas for improving the product and the learning
  logic, and help fix the red flags one by one. This is a collaboration,
  not an audit report.

## Known concerns — flashcards logic (current focus)

- The owner is **not happy with the current flashcard logic**: how cards are
  generated and obtained (so far they were extracted from exam-question
  files). Question quality and fit for learning may suffer.
- **Idea to explore (not decided):** generate flashcards on demand from a
  prompt — e.g. the student says "make me flashcards for this chapter" and a
  card set is produced for that topic/chapter, instead of only extracting
  cards from predefined exam-question files.
- Treat this as a hypothesis to validate, not a requirement: compare the
  trade-offs (source fidelity vs. flexibility, hallucination risk, cost,
  review/quality control) and propose the generation logic you think works
  best for medical students.
- **Focus on logic first.** UI/UX polish is intentionally deprioritised at
  the start — ignore cosmetic frontend work unless it blocks testing the logic.

## Structure

- `backend/app/` — `main.py`, `config.py`, `database.py`
  - `routers/` book, question, flash_cards, voice
  - `services/`, `repository/`, `models/`, `schemas/`, `clients/`, `dependencies/`, `mcp/`
- `backend/alembic/` — migrations (schema is owned by Alembic, NOT `create_all`)
- `backend/tests/` — pytest; `backend/evals/` — eval harness
- `backend/data/books/`, `backend/data/flash_cards/` — data (books, flashcards)
- `frontend/` — `index.html`, `css/`, `js/{api,utils,features}`
- `scripts/` — DB and book export/import (`export-db.sh`, `import-db.sh`, `export-books.sh`, `import-books.sh`)
- `docs/` — plans (`voice-mode-plan.md`, `full-cards-modal-redesign-plan.md`)
- `backups/` — DB dumps, **gitignored, never commit** (they contain all your data)
- In the root: `ocjena-pitanja-lokalna-baza*.md`, `lista-prije-i-poslije-v2.md` — eval artefacts (large, ~500 KB), read only when needed.

## Running and tests

```bash
./setup.sh                                  # first run on a new device (asks for API keys)
docker compose up -d --build                # normal start; app :8000, MCP :8000/mcp
(cd backend && uv run pytest)               # tests
(cd backend && uv run ruff check .)         # lint (B008 is ignored — FastAPI Depends idiom)
(cd backend && uv run mypy app)             # typecheck
```

- Python 3.11+, package management: `uv` (not pip). Dependencies in `backend/pyproject.toml`.
- Keys go in `backend/.env` (gitignored) — **never read, print, or commit `.env` contents.**
- Embeddings live in Postgres, not in git. Moving the DB: `scripts/export-db.sh` → `import-db.sh` (no re-embedding / OpenAI cost).

## Working rules

- Read the relevant files before editing; change minimally, do not refactor unrelated code.
- Never commit `backups/`, dumps, `.env*`, or caches. `reklame/` is unrelated and untracked — do not touch it without asking.
- After backend changes: run tests and lint, then `docker compose up -d --build`.
- Database changes go through a new Alembic migration, never manual edits in the database.
- Reply in English, clearly and without sugar-coating.
