#!/usr/bin/env bash
# Import embedding rows exported by scripts/export-books.sh, WITHOUT touching
# anything else in the DB (flashcards/progress stay). Idempotent: rows whose
# node_id already exists here are skipped, so re-running is safe.
#   scripts/import-books.sh backups/new-books.csv backups/new-books.books.csv
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

CHUNKS="${1:-backups/new-books.csv}"
BOOKS="${2:-backups/new-books.books.csv}"
for f in "$CHUNKS" "$BOOKS"; do
  [[ -f "$f" ]] || { echo "Fajl ne postoji: $f"; exit 1; }
done

ENV_FILE="$ROOT_DIR/backend/.env"
get_env() { grep -E "^${1}=" "$ENV_FILE" 2>/dev/null | tail -n1 | cut -d= -f2-; }
PGUSER="$(get_env POSTGRES_USER)"; PGUSER="${PGUSER:-postgres}"
PGDB="$(get_env POSTGRES_DB)";     PGDB="${PGDB:-streber}"

# Copy CSVs INTO the db container (stdin COPY through docker exec is flaky).
docker compose cp "$CHUNKS" db:/tmp/streber-chunks.csv
docker compose cp "$BOOKS" db:/tmp/streber-books.csv

docker compose exec -T db psql -U "$PGUSER" -d "$PGDB" -v ON_ERROR_STOP=1 <<'SQL'
CREATE TEMP TABLE stage_chunks(text text, metadata_ text, node_id text, embedding text);
\copy stage_chunks FROM '/tmp/streber-chunks.csv' CSV HEADER
INSERT INTO data_book_embeddings(text, metadata_, node_id, embedding)
SELECT text, metadata_::json, node_id, embedding::vector FROM stage_chunks s
WHERE NOT EXISTS (SELECT 1 FROM data_book_embeddings d WHERE d.node_id = s.node_id);
SQL

HAS_REGISTRY="$(docker compose exec -T db psql -U "$PGUSER" -d "$PGDB" -Atc "SELECT to_regclass('public.indexed_books') IS NOT NULL")"
if [[ "$HAS_REGISTRY" != "t" ]]; then
  echo "UPOZORENJE: indexed_books tabela ne postoji ovdje — registar knjiga preskačem, chunkovi su uvezeni."
else
  docker compose exec -T db psql -U "$PGUSER" -d "$PGDB" -v ON_ERROR_STOP=1 <<'SQL'
CREATE TEMP TABLE stage_books(file_path text, file_name text, content_hash text,
  size_bytes bigint, subject text, chunk_count int, indexed_at timestamptz);
\copy stage_books FROM '/tmp/streber-books.csv' CSV HEADER
INSERT INTO indexed_books(file_path, file_name, content_hash, size_bytes, subject, chunk_count, indexed_at)
SELECT file_path, file_name, content_hash, size_bytes, subject, chunk_count, indexed_at
FROM stage_books
ON CONFLICT (file_path) DO UPDATE SET content_hash=EXCLUDED.content_hash,
  chunk_count=EXCLUDED.chunk_count, indexed_at=EXCLUDED.indexed_at;
SQL
fi

echo "OK: nove knjige uvezene (INSERT 0 = sve već postojalo). Provjeri: GET /books ili search."
