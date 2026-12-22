"""Neon-ready DB/indexing: URL resolution, deterministic node ids, dedupe-by-hash."""
from unittest.mock import MagicMock

from app.config import Settings
from app.repository.book_repository import BookRepository, deterministic_node_id
from app.services.book_service import BookService


def _settings(**kw):
    base = {"postgres_user": "u", "postgres_password": "p", "postgres_host": "localhost",
            "postgres_port": 5432, "postgres_db": "db", "database_url": ""}
    base.update(kw)
    return Settings(**base)


def test_resolved_url_neon_enforces_sslmode():
    s = _settings(database_url="postgres://u:p@ep-x.eu-central-1.aws.neon.tech/db")
    url = s.resolved_database_url
    assert url.startswith("postgresql+psycopg://")
    assert "sslmode=require" in url


def test_resolved_url_keeps_explicit_sslmode():
    s = _settings(database_url="postgresql://u:p@host.example/db?sslmode=require&channel_binding=require")
    assert "sslmode=require" in s.resolved_database_url
    assert "channel_binding=require" in s.resolved_database_url


def test_resolved_url_localhost_no_sslmode_forced():
    s = _settings(database_url="postgres://u:p@localhost:5432/db")
    assert "sslmode" not in s.resolved_database_url


def test_resolved_url_falls_back_to_postgres_parts():
    s = _settings()
    assert s.resolved_database_url.startswith("postgresql+psycopg://u:p@localhost:5432/db")


def test_deterministic_node_id_stable_and_path_independent():
    a = deterministic_node_id("hash1", "text-embedding-3-small", "chunk text")
    b = deterministic_node_id("hash1", "text-embedding-3-small", "chunk text")
    assert a == b
    assert a != deterministic_node_id("hash2", "text-embedding-3-small", "chunk text")
    assert a != deterministic_node_id("hash1", "text-embedding-3-small", "other text")


def test_index_books_skips_unchanged_by_content_hash(tmp_path):
    book = tmp_path / "books" / "a.pdf"
    book.parent.mkdir(parents=True)
    book.write_bytes(b"%PDF-fake-content")
    from app.services.book_service import file_sha256
    digest = file_sha256(book)
    row = MagicMock(content_hash=digest, indexed_at="2026-01-01")
    db = MagicMock()
    db.query.return_value.filter_by.return_value.first.return_value = row
    svc = BookService(route=[tmp_path / "books"], settings=_settings(), embed_model=MagicMock())
    repo = MagicMock()
    svc.vector_repository = repo
    _index, documents, skipped = svc.index_books([book], db=db)
    assert skipped == 1
    assert documents == []
    repo.create_index.assert_not_called()


def test_delete_vectors_uses_physical_table(monkeypatch):
    import app.repository.book_repository as repo_mod
    captured = {}

    class FakeResult:
        rowcount = 3

    class FakeConn:
        def execute(self, stmt, params):
            captured["sql"] = str(stmt)
            captured["params"] = params
            return FakeResult()

        def __enter__(self): return self
        def __exit__(self, *a): return False

    class FakeEngine:
        def begin(self): return FakeConn()

    monkeypatch.setattr(repo_mod, "engine", FakeEngine())
    repo = BookRepository(settings=_settings(), embed_model=MagicMock())
    n = repo.delete_vectors_by_hash("abc123")
    assert n == 3
    assert '"data_book_embeddings"' in captured["sql"]
    assert "metadata_->>'content_hash'" in captured["sql"]
    assert captured["params"] == {"h": "abc123"}
