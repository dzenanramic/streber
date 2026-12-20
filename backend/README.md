# Streber — MCP Server

FastAPI + pgvector RAG over pathology books (llama-index), exposed as MCP tools.

---

## English

### Run

From the repo root (`streber/`):

First run on a new device — no `backend/.env` yet: the wizard asks for the
DeepSeek / OpenAI / TypeSafe keys (hidden input), writes them to
`backend/.env`, and then starts the stack:

```bash
./setup.sh
```

Already configured? Just start it:

```bash
docker compose up -d --build
```

### Moving the database to another device (no re-embedding)

Embeddings live in Postgres, not in git. Dump once, restore on the new
device — zero OpenAI calls:

```bash
scripts/export-db.sh                      # old device -> backups/streber-*.dump (20 MB-ish)
# copy the .dump file over (USB / scp / cloud), verify with sha256sum
scripts/import-db.sh backups/streber-*.dump   # new device, after ./setup.sh
docker compose up -d --build
```

`backups/` is gitignored — dumps contain all your data, never commit them.

### Syncing only new books back (no re-embedding, no overwrite)

Indexed 3 new books on the other device? Move just those rows — local
flashcards/progress on this device stay untouched, and re-running import
is safe (rows are de-duplicated by `node_id`):

```bash
# device where the books were indexed, embedding rows for named files only:
scripts/export-books.sh "Knjiga A.pdf" "Knjiga B.docx"
# copy the 3 book files themselves + backups/new-books*.csv to this device
scripts/import-books.sh backups/new-books.csv backups/new-books.books.csv
```

- `-d` — run in background. `--build` — rebuild the image first (needed after code changes).

App: `http://localhost:8000` · MCP endpoint: `http://localhost:8000/mcp`

### MCP tools

| Tool | What it does |
|---|---|
| `search_books(question, top_k=10)` | Searches the books, returns text chunks with source file and score |
| `ask_question(question)` | Answers using LLM over the found chunks |
| `list_books()` | Lists book names in `data/book` |

### Connect an MCP client

Any MCP client (Claude Code, Cursor, Claude Desktop) discovers tools via
`initialize → tools/list → tools/call` on the streamable HTTP endpoint.

```json
{
  "mcpServers": {
    "streber": {
      "type": "streamable-http",
      "url": "http://localhost:8000/mcp"
    }
  }
}
```

Raw HTTP: POST to `/mcp`, use the `Mcp-Session-Id` header from the `initialize` response (`curl -L` because of the `/mcp` → `/mcp/` redirect).

### Config

`.env` in this folder: `DEEPSEEK_API_KEY`, `TYPESAFE_API_KEY`, `OPEN_API_KEY`,
`POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`.

- `enable_mcp` (default `true`) — kill switch; set to `false` to disable `/mcp`.
- `mcp_path` (default `/mcp`).
- No auth yet — the port is bound to localhost only.

### Tests

```bash
UV_CACHE_DIR=/tmp/uv-cache uv run pytest tests/ -v
```

Unit test for `retrieve()` (all external boundaries mocked, no database needed)
+ tool registration test.



## Dijeljena baza (Neon) — svi uređaji, bez re-indeksiranja

Defaultni `compose.yaml` nema lokalnu bazu: backend se spaja na dijeljenu
Neon Postgres+pgvector bazu preko `DATABASE_URL` u `backend/.env`
(direktni, ne-poolovani connection string sa `?sslmode=require`).
Svi uređaji s istim `DATABASE_URL` vide iste embedinge knjiga i isti
FSRS napredak flashcards-a.

```bash
# 1) backend/.env: DATABASE_URL=postgresql://...@...neon.tech/...?sslmode=require
#    (+ DEEPSEEK_API_KEY, OPEN_API_KEY, TYPESAFE_API_KEY)
docker compose up -d --build   # alembic upgrade head se vrti automatski prije uvicorna
```

Prvo punjenje Neona (jednom, sa starog uređaja):

```bash
psql "$DATABASE_URL" -c "CREATE EXTENSION IF NOT EXISTS vector;"
pg_restore --no-owner --no-acl -d "$DATABASE_URL" backups/streber-<datum>.dump
```

Stanje bez Neona: sirovi PDF/DOCX fajlovi NE putuju u Postgres — na drugom
uređaju knjige se vide (`GET /books/` → `"on_disk": false`), a pretraga,
pitanja, MCP i flashcards rade 100% iz Neona. Fajlove iz `data/books/`
kopiraj zasebno samo ako ti treba download/re-indeksiranje.

Lokalna privatna varijanta (sve ostaje na tvom disku):

```bash
docker compose -f compose.yaml -f compose.local.yaml up -d --build
scripts/export-db.sh   # dump u backups/ za selidbu/prenos
```
