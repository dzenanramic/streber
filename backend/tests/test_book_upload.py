import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.config import Settings, get_settings
from app.database import Base, get_db
from app.dependencies.book_dependencies import get_book_service
from app.main import app
from app.models import indexed_book  # noqa: F401 ensure table registered
from app.services.book_service import BookService


@pytest.fixture()
def client(tmp_path):
    engine = create_engine("sqlite+pysqlite:///:memory:", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    svc = BookService(route=[tmp_path / "books"])
    svc.index_single_book = lambda path, db=None: 3  # stub: no pgvector in tests
    app.dependency_overrides[get_db] = lambda: session
    app.dependency_overrides[get_book_service] = lambda: svc
    app.dependency_overrides[get_settings] = lambda: Settings(max_upload_bytes=1024 * 1024)
    yield TestClient(app), tmp_path, session
    app.dependency_overrides.clear()


def test_upload_pdf_saves_and_indexes(client):
    c, root, _session = client
    r = c.post("/books/upload", files=[("files", ("a.pdf", b"%PDF-fake", "application/pdf"))])
    assert r.status_code == 201, r.text
    assert (root / "books" / "a.pdf").exists()
    assert r.json()["uploaded"][0]["indexed"] is True


def test_upload_bad_extension_422(client):
    c, _, _ = client
    for name in ("a.doc", "a.txt", "a.exe"):
        r = c.post("/books/upload", files=[("files", (name, b"x", "application/octet-stream"))])
        assert r.status_code == 422, (name, r.status_code)


def test_upload_traversal_sanitized(client):
    c, root, _ = client
    r = c.post("/books/upload", files=[("files", ("../../evil.pdf", b"%PDF", "application/pdf"))])
    assert r.status_code == 201
    assert (root / "books" / "evil.pdf").exists()
    assert not (root / "evil.pdf").exists()


def test_upload_oversized_413_no_partial(client):
    c, root, _ = client
    big = b"x" * (1024 * 1024 + 1)
    r = c.post("/books/upload", files=[("files", ("big.pdf", big, "application/pdf"))])
    assert r.status_code == 413
    assert not (root / "books" / "big.pdf").exists()


def test_upload_duplicate_skipped(client):
    c, root, _ = client
    f = [("files", ("a.pdf", b"same-bytes", "application/pdf"))]
    assert c.post("/books/upload", files=f).json()["uploaded"][0]["duplicate"] is False
    r2 = c.post("/books/upload", files=[("files", ("other.pdf", b"same-bytes", "application/pdf"))])
    assert r2.json()["uploaded"][0]["duplicate"] is True
    assert not (root / "books" / "other.pdf").exists()


def test_delete_by_id_removes_row_and_file(client, monkeypatch):
    c, root, _session = client
    c.post("/books/upload", files=[("files", ("a.pdf", b"data-bytes", "application/pdf"))])
    listed = c.get("/books/").json()["books"]
    book_id = listed[0]["id"]; assert book_id
    # stub vector deletion (no pgvector in tests)
    svc = app.dependency_overrides[get_book_service]()
    deleted = []
    svc.vector_repository = type("R", (), {"delete_vectors_by_hash": lambda self, h: deleted.append(h)})()
    r = c.delete(f"/books/{book_id}")
    assert r.status_code == 200 and deleted
    assert not (root / "books" / "a.pdf").exists()
    assert c.get("/books/").json()["files"] == 0


def test_failed_autoindex_leaves_unindexed_and_sanitized_error(client):
    c, _root, _session = client
    svc = app.dependency_overrides[get_book_service]()
    def boom(path, db=None): raise RuntimeError("secret-internal-detail")
    svc.index_single_book = boom
    r = c.post("/books/upload", files=[("files", ("a.pdf", b"%PDF-x", "application/pdf"))])
    u = r.json()["uploaded"][0]
    assert u["indexed"] is False and "secret-internal-detail" not in (u["error"] or "")
    assert c.get("/books/").json()["books"][0]["indexed"] is False


def test_delete_reports_vectors_deleted_false_on_failure(client):
    c, _root, _ = client
    c.post("/books/upload", files=[("files", ("a.pdf", b"data-bytes", "application/pdf"))])
    book_id = c.get("/books/").json()["books"][0]["id"]
    svc = app.dependency_overrides[get_book_service]()
    def boom(self, h): raise RuntimeError("pg down")
    svc.vector_repository = type("R", (), {"delete_vectors_by_hash": boom})()
    r = c.delete(f"/books/{book_id}")
    assert r.json()["vectors_deleted"] is False
