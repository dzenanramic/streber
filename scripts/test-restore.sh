#!/usr/bin/env bash
# Prove a backup restores: load it into a throwaway database and count rows.
#   scripts/test-restore.sh [dump]      # default: newest daily backup
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
IMAGE="pgvector/pgvector:pg18"
DUMP="${1:-$(ls -1t "$ROOT_DIR"/backups/daily/*.dump | head -n1)}"
NAME="streber-restore-test-$$"

docker run -d --rm --name "$NAME" -e POSTGRES_PASSWORD=test -e POSTGRES_DB=streber "$IMAGE" >/dev/null
trap 'docker stop "$NAME" >/dev/null' EXIT
# -h: the temporary server used during initialisation does not listen on TCP.
for _ in $(seq 1 60); do
  docker exec "$NAME" pg_isready -q -h 127.0.0.1 -U postgres && break
  sleep 1
done
docker exec -i "$NAME" pg_restore --exit-on-error --no-owner --no-privileges -h 127.0.0.1 -U postgres -d streber < "$DUMP"
echo "Restored $DUMP:"
docker exec "$NAME" psql -h 127.0.0.1 -U postgres -d streber -Atc \
  "select 'cards: ' || count(*) from flashcards union all
   select 'reviews: ' || count(*) from review_logs union all
   select 'book chunks: ' || count(*) from data_book_embeddings"
