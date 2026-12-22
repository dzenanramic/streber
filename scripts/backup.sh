#!/usr/bin/env bash
# Daily database backup: dump, verify it can be read, copy to a second place.
#   scripts/backup.sh
# Second place: BACKUP_COPY_DIR (environment or backend/.env). Point it at a
# USB stick or a synced cloud folder; the default is on the same disk.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="$ROOT_DIR/backend/.env"
IMAGE="pgvector/pgvector:pg18"   # pg_dump must be at least as new as the server
KEEP=30
get_env() { grep -E "^${1}=" "$ENV_FILE" 2>/dev/null | tail -n1 | cut -d= -f2- | tr -d "\"'" || true; }

umask 077
OUT_DIR="$ROOT_DIR/backups/daily"
COPY_DIR="${BACKUP_COPY_DIR:-$(get_env BACKUP_COPY_DIR)}"
COPY_DIR="${COPY_DIR:-$HOME/streber-backups}"
mkdir -p "$OUT_DIR"
OUT="$OUT_DIR/streber-$(date +%Y%m%d-%H%M%S).dump"
trap 'rm -f "$OUT.part"' EXIT

URL="$(get_env DATABASE_URL | sed -E 's#^postgresql\+psycopg://#postgresql://#')"
if [[ -n "$URL" ]]; then
  # The URL travels in the environment so the password never shows in `ps`.
  PGURL="$URL" docker run --rm -e PGURL "$IMAGE" sh -c 'pg_dump -Fc --no-owner --no-privileges "$PGURL"' > "$OUT.part"
else
  cd "$ROOT_DIR"
  PGUSER="$(get_env POSTGRES_USER)"; PGDB="$(get_env POSTGRES_DB)"
  docker compose -f compose.yaml -f compose.local.yaml exec -T db \
    pg_dump -Fc -U "${PGUSER:-postgres}" -d "${PGDB:-streber}" > "$OUT.part"
fi

# A truncated or empty dump fails here instead of being discovered during a restore.
docker run --rm -i "$IMAGE" pg_restore --list < "$OUT.part" | grep -q "TABLE DATA public flashcards"
mv "$OUT.part" "$OUT"
echo "OK: $OUT ($(du -h "$OUT" | cut -f1))"

if [[ ! -d "$COPY_DIR" && "$COPY_DIR" != "$HOME/streber-backups" ]]; then
  echo "ERROR: second backup location is not available: $COPY_DIR" >&2
  exit 1
fi
mkdir -p "$COPY_DIR"
cp "$OUT" "$COPY_DIR/"
echo "Copied to $COPY_DIR"
if [[ "$(stat -c %d "$COPY_DIR")" == "$(stat -c %d "$OUT_DIR")" ]]; then
  echo "WARNING: the copy is on the same disk. Set BACKUP_COPY_DIR to a USB stick or cloud folder."
fi

for dir in "$OUT_DIR" "$COPY_DIR"; do
  ls -1t "$dir"/streber-*.dump | tail -n +$((KEEP + 1)) | xargs -r rm --
done
