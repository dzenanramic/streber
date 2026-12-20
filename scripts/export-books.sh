#!/usr/bin/env bash
# Export ONLY the embedding rows (+ registry rows) for named books from this
# device's DB, e.g. after indexing 3 new books elsewhere:
#   scripts/export-books.sh "Knjiga A.pdf" "Knjiga B.docx"
# Produces backups/new-books.csv and backups/new-books.books.csv to copy over.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if [[ $# -lt 1 ]]; then
  echo "Usage: scripts/export-books.sh <file_name> [<file_name> ...]"
  echo "(imena tačno kako stoje u metadata/file_name, npr. \"Patologija skripta_....pdf\")"
  exit 1
fi

ENV_FILE="$ROOT_DIR/backend/.env"
get_env() { grep -E "^${1}=" "$ENV_FILE" 2>/dev/null | tail -n1 | cut -d= -f2-; }
PGUSER="$(get_env POSTGRES_USER)"; PGUSER="${PGUSER:-postgres}"
PGDB="$(get_env POSTGRES_DB)";     PGDB="${PGDB:-streber}"

IN_LIST=""
for name in "$@"; do
  esc="${name//\'/\'\'}"
  IN_LIST+="'$esc',"
done
IN_LIST="${IN_LIST%,}"

mkdir -p backups
docker compose exec -T db psql -U "$PGUSER" -d "$PGDB" -v ON_ERROR_STOP=1 -c \
  "\copy (SELECT text, metadata_::text, node_id, embedding::text FROM data_book_embeddings WHERE metadata_->>'file_name' IN ($IN_LIST)) TO STDOUT CSV HEADER" \
  > backups/new-books.csv

HAS_REGISTRY="$(docker compose exec -T db psql -U "$PGUSER" -d "$PGDB" -Atc "SELECT to_regclass('public.indexed_books') IS NOT NULL")"
if [[ "$HAS_REGISTRY" == "t" ]]; then
  docker compose exec -T db psql -U "$PGUSER" -d "$PGDB" -v ON_ERROR_STOP=1 -c \
    "\copy (SELECT file_path, file_name, content_hash, size_bytes, subject, chunk_count, indexed_at FROM indexed_books WHERE file_name IN ($IN_LIST)) TO STDOUT CSV HEADER" \
    > backups/new-books.books.csv
else
  # Tabela registra još ne postoji na ovoj bazi (migracije nisu puštene) —
  # chunkovi su bitni dio, registar se može rekonstruisati iz metapodataka.
  echo "file_path,file_name,content_hash,size_bytes,subject,chunk_count,indexed_at" > backups/new-books.books.csv
  echo "UPOZORENJE: indexed_books tabela ne postoji na ovoj bazi — registar preskočen."
fi

ROWS=$(($(wc -l < backups/new-books.csv) - 1))
echo "Exportovano chunkova: $ROWS"
echo "Fajlovi: backups/new-books.csv , backups/new-books.books.csv"
echo "Ne zaboravi: i same knjige moraju na ciljni uređaj u backend/data/books/ (ili book/)."
echo "Import ovdje: scripts/import-books.sh backups/new-books.csv backups/new-books.books.csv"
