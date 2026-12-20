#!/usr/bin/env bash
# Export the whole Postgres database (books, chunks, embeddings, flash cards)
# into one portable file. Copy backups/*.dump to the new device and run
# scripts/import-db.sh there — no re-embedding, no OpenAI calls.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

ENV_FILE="$ROOT_DIR/backend/.env"
get_env() { grep -E "^${1}=" "$ENV_FILE" 2>/dev/null | tail -n1 | cut -d= -f2-; }

PGUSER="$(get_env POSTGRES_USER)"; PGUSER="${PGUSER:-postgres}"
PGDB="$(get_env POSTGRES_DB)";     PGDB="${PGDB:-streber}"

if ! docker compose -f compose.yaml -f compose.local.yaml ps db 2>/dev/null | grep -q "Up"; then
  echo "DB service is not running. Start it first: docker compose -f compose.yaml -f compose.local.yaml up -d db"
  exit 1
fi

mkdir -p backups
OUT="backups/streber-$(date +%Y%m%d-%H%M%S).dump"

echo "Dumping db '$PGDB' -> $OUT ..."
docker compose -f compose.yaml -f compose.local.yaml exec -T db pg_dump -Fc -U "$PGUSER" -d "$PGDB" > "$OUT"

if [[ ! -s "$OUT" ]]; then
  echo "ERROR: dump is empty, something failed." >&2
  exit 1
fi

echo "OK: $OUT ($(du -h "$OUT" | cut -f1))"
echo "Checksum (provjeri na novom uređaju da je fajl cijel prenesen):"
sha256sum "$OUT" | cut -d' ' -f1
echo
echo "Dalje: kopiraj $OUT na novi uređaj (USB / scp / cloud), pa tamo:"
echo "  ./setup.sh                    # ključevi u backend/.env"
echo "  scripts/import-db.sh $OUT     # vrati bazu — BEZ re-embedinga"
