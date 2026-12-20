"""Backfill legacy data_book_embeddings rows to deterministic node_ids and dedupe.

Idempotent, zero OpenAI calls. Run inside the backend (host or container):

    cd backend && uv run python scripts/backfill_indexed_books.py

Steps: hash files in data/books/ -> rewrite node_id + _node_content.id_ +
metadata (content_hash, embedding_model, relative file_path) -> delete
duplicates by (content_hash, md5(text)) -> unique index on node_id ->
upsert indexed_books rows.
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sqlalchemy import text  # noqa: E402

from app.database import engine  # noqa: E402
from app.models.indexed_book import IndexedBook  # noqa: E402
from app.repository.book_repository import EMBED_MODEL, deterministic_node_id  # noqa: E402
from app.services.book_service import file_sha256  # noqa: E402

BOOKS_DIR = Path(__file__).resolve().parent.parent / "data" / "books"
SUPPORTED = {".pdf", ".docx"}


def main() -> int:
    files = {}
    if BOOKS_DIR.exists():
        for f in sorted(BOOKS_DIR.iterdir()):
            if f.is_file() and f.suffix.lower() in SUPPORTED:
                files[f.name] = (file_sha256(f), f.stat().st_size, f"books/{f.name}")
    print(f"files on disk: {len(files)}")

    IndexedBook.__table__.create(engine, checkfirst=True)

    with engine.begin() as conn:
        rows = conn.execute(text('SELECT id, node_id, text, metadata_ FROM "data_book_embeddings"')).fetchall()
        print(f"rows before: {len(rows)}")

        # 1) Rewrite each row to its deterministic node_id + enriched metadata.
        for row_id, _old_node_id, chunk_text, meta_raw in rows:
            meta = meta_raw if isinstance(meta_raw, dict) else json.loads(meta_raw or "{}")
            file_name = meta.get("file_name", "")
            info = files.get(file_name)
            content_hash = info[0] if info else meta.get("content_hash", "")
            rel_path = info[2] if info else f"books/{file_name}"
            new_node_id = deterministic_node_id(content_hash, EMBED_MODEL, chunk_text or "")
            meta["content_hash"] = content_hash
            meta["embedding_model"] = EMBED_MODEL
            meta["file_path"] = rel_path
            raw_node_content = meta.get("_node_content")
            if raw_node_content:
                try:
                    nc = json.loads(raw_node_content) if isinstance(raw_node_content, str) else dict(raw_node_content)
                    nc["id"] = new_node_id
                    meta["_node_content"] = json.dumps(nc)
                except Exception:
                    pass
            conn.execute(
                text('UPDATE "data_book_embeddings" SET node_id=:nid, metadata_=CAST(:meta AS json) WHERE id=:id'),
                {"nid": new_node_id, "meta": json.dumps(meta), "id": row_id},
            )

        # 2) Dedupe: keep lowest id per (content_hash, md5(text)); fallback file_name.
        deleted = conn.execute(text("""
            DELETE FROM "data_book_embeddings" d
            USING "data_book_embeddings" k
            WHERE d.id > k.id
              AND COALESCE(d.metadata_->>'content_hash', '') = COALESCE(k.metadata_->>'content_hash', '')
              AND (d.metadata_->>'content_hash' != '' OR d.metadata_->>'file_name' = k.metadata_->>'file_name')
              AND md5(d.text) = md5(k.text)
        """)).rowcount or 0
        print(f"duplicates deleted: {deleted}")

        # 3) Unique index on node_id (only valid after dedupe).
        conn.execute(text('CREATE UNIQUE INDEX IF NOT EXISTS uq_data_book_embeddings_node_id ON "data_book_embeddings" (node_id)'))

        # 4) Upsert indexed_books from files on disk + surviving chunk counts.
        counts = {}
        for fname, ch, n in conn.execute(text(
            "SELECT metadata_->>'file_name', metadata_->>'content_hash', COUNT(*) "
            "FROM \"data_book_embeddings\" GROUP BY 1, 2"
        )).fetchall():
            counts[(fname, ch)] = n
        for file_name, (content_hash, size_bytes, rel_path) in files.items():
            chunk_count = counts.get((file_name, content_hash), 0)
            existing = conn.execute(
                text("SELECT id FROM indexed_books WHERE file_path=:p OR file_name=:n OR content_hash=:h"),
                {"p": rel_path, "n": file_name, "h": content_hash},
            ).first()
            if existing:
                conn.execute(
                    text("UPDATE indexed_books SET file_path=:p, file_name=:n, content_hash=:h, size_bytes=:s, chunk_count=:c, indexed_at=NOW() WHERE id=:id"),
                    {"p": rel_path, "n": file_name, "h": content_hash, "s": size_bytes, "c": chunk_count, "id": existing[0]},
                )
            else:
                conn.execute(
                    text("INSERT INTO indexed_books (file_path, file_name, content_hash, size_bytes, chunk_count, indexed_at) VALUES (:p,:n,:h,:s,:c,NOW())"),
                    {"p": rel_path, "n": file_name, "h": content_hash, "s": size_bytes, "c": chunk_count},
                )

        remaining = conn.execute(text('SELECT COUNT(*) FROM "data_book_embeddings"')).scalar()
        distinct = conn.execute(text('SELECT COUNT(*) FROM (SELECT DISTINCT COALESCE(metadata_->>\'content_hash\', metadata_->>\'file_name\'), md5(text) FROM "data_book_embeddings") t')).scalar()
        books = conn.execute(text("SELECT COUNT(*) FROM indexed_books")).scalar()
        print(f"rows after: {remaining} (distinct content/text: {distinct}), indexed_books: {books}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
