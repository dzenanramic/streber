#!/usr/bin/env bash
# Restore a dump made by scripts/export-db.sh into the local Postgres.
# WARNING: --clean drops existing tables first. This is the point on a fresh
# device (empty DB), but think twice before running it over a live one.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

ENV_FILE="$ROOT_DIR/backend/.env"
get_env() { grep -E "^${1}=" "$ENV_FILE" 2>/dev/null | tail -n1 | cut -d= -f2-; }

PGUSER="$(get_env POSTGRES_USER)"; PGUSER="${PGUSER:-postgres}"
PGDB="$(get_env POSTGRES_DB)";     PGDB="${PGDB:-streber}"

DUMP="${1:-}"
if [[ -z "$DUMP" ]]; then
  DUMP="$(ls -t backups/*.dump 2>/dev/null | head -n1 || true)"
fi
if [[ -z "$DUMP" || ! -f "$DUMP" ]]; then
  echo "Usage: scripts/import-db.sh <path-to-streber-*.dump>"
  ls backups/*.dump 2>/dev/null || echo "(nema dumpova u backups/)"
  exit 1
fi

echo "Dump: $DUMP ($(du -h "$DUMP" | cut -f1))"
echo "Cilj: db '$PGDB' (user $PGUSER). Postojeće tabele će biti DROP-ovane pa vraćene iz dumpa."
read -rp "Continue? [y/N] " reply
[[ "$reply" =~ ^[Yy] ]] || { echo "Prekinuto."; exit 1; }

echo "Starting db (if needed) ..."
docker compose -f compose.yaml -f compose.local.yaml up -d db
for _ in $(seq 1 30); do
  if docker compose -f compose.yaml -f compose.local.yaml exec -T db pg_isready -U "$PGUSER" -d "$PGDB" >/dev/null 2>&1; then
    break
  fi
  sleep 2
done

echo "Restoring ..."
docker compose -f compose.yaml -f compose.local.yaml exec -T db pg_restore --clean --if-exists --no-owner \
  -U "$PGUSER" -d "$PGDB" < "$DUMP"

echo "OK: baza vraćena. Pokreni backend: docker compose -f compose.yaml -f compose.local.yaml up -d --build"
