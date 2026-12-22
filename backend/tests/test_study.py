"""Daily practice, grading, reporting, uploads and the same-origin guard."""

from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.clients.jev_client import get_jev_client
from app.config import Settings, get_settings
from app.database import Base, get_db
from app.dependencies.book_dependencies import get_book_service
from app.dependencies.flash_card_dependencies import get_subject_service
from app.main import app
from app.models import BookSection, ReviewLog
from app.repository.flash_cards_repository import FlashCardsRepository, start_of_day
from app.schemas.flash_cards_schema import FlashCardIn
from app.services.book_service import BookService
from app.services.subject_service import SubjectService


@pytest.fixture()
def env(tmp_path):
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    books = BookService(route=[tmp_path / "books"])
    books.index_single_book = lambda path, db=None: 1
    app.dependency_overrides[get_db] = lambda: session
    app.dependency_overrides[get_book_service] = lambda: books
    app.dependency_overrides[get_subject_service] = lambda: SubjectService(tmp_path / "subjects")
    app.dependency_overrides[get_settings] = lambda: Settings(new_cards_per_day=3)
    yield TestClient(app), session, tmp_path
    app.dependency_overrides.clear()
    session.close()


def _add(session, n, prefix="Pitanje"):
    repo = FlashCardsRepository(session)
    return [
        repo.create_flash_card(FlashCardIn(subject="patologija", question=f"{prefix} {i}?", answers=["odgovor"]))
        for i in range(n)
    ]


def _session(client, limit=20):
    r = client.get(f"/flash-cards/session?subject=patologija&limit={limit}")
    assert r.status_code == 200, r.text
    return r.json()


def test_reviewed_card_serialises(env):
    """Regression: a datetime due_at crashed every response containing a reviewed card."""
    client, session, root = env
    folder = root / "subjects" / "patologija"
    folder.mkdir(parents=True)
    (folder / "a.docx").write_text("x")
    card = _add(session, 1)[0]
    assert client.post(f"/flash-cards/{card.id}/review", json={"rating": 3}).status_code == 200
    for url in ("/flash-cards/?subject=patologija", f"/flash-cards/by-ids?ids={card.id}"):
        r = client.get(url)
        assert r.status_code == 200, r.text
        assert r.json()[0]["reps"] == 1 and r.json()[0]["due_at"].endswith(("Z", "+00:00"))


def test_session_caps_new_cards_per_day_without_repeats(env):
    client, session, _ = env
    _add(session, 10)
    first = _session(client)
    assert len(first) == 3 == len({c["id"] for c in first})
    for card in first:
        client.post(f"/flash-cards/{card['id']}/review", json={"rating": 3})
    assert _session(client) == []  # quota used, nothing due yet


def test_session_puts_due_cards_first(env):
    client, session, _ = env
    cards = _add(session, 5)
    client.post(f"/flash-cards/{cards[4].id}/review", json={"rating": 1})
    cards[4].progress.due_at = datetime.now(UTC) - timedelta(minutes=1)
    session.commit()
    got = _session(client)
    assert got[0]["id"] == cards[4].id
    assert len(got) == 3  # 1 due + the 2 new left today
    assert len(_session(client, limit=1)) == 1


def test_due_excludes_new_cards(env):
    client, session, _ = env
    _add(session, 2)
    assert client.get("/flash-cards/due").json() == []
    stats = client.get("/flash-cards/stats?subject=patologija").json()
    assert (stats["due"], stats["new"], stats["new_today"]) == (0, 2, 2)


def test_evaluate_only_suggests_and_reveal_counts_as_again(env):
    client, session, _ = env
    card = _add(session, 1)[0]

    class Jev:
        async def evaluate_answer(self, *a):
            return {"probability": 0.9, "score": 4}

    app.dependency_overrides[get_jev_client] = Jev
    r = client.post(f"/flash-cards/{card.id}/evaluate", json={"user_answer": "x"})
    assert r.json()["suggested_rating"] == 3
    assert session.query(ReviewLog).count() == 0
    r = client.post(f"/flash-cards/{card.id}/review", json={"rating": 4, "revealed": True})
    assert r.json()["rating"] == 1
    assert session.query(ReviewLog).one().rating == 1


def test_reported_card_leaves_practice(env):
    client, session, _ = env
    card = _add(session, 1)[0]
    assert client.post(f"/flash-cards/{card.id}/report", json={"note": "netačno"}).status_code == 204
    assert _session(client) == []
    assert client.get("/flash-cards/stats").json()["total"] == 0


def test_day_starts_at_local_midnight():
    now = datetime(2026, 6, 30, 23, 30, tzinfo=UTC)  # already 1 July in Sarajevo
    assert start_of_day("Europe/Sarajevo", now) == datetime(2026, 6, 30, 22, 0, tzinfo=UTC)


def _upload(client, url, name, data):
    return client.post(url, files=[("files", (name, data, "application/pdf"))])


def test_reupload_keeps_the_existing_book(env):
    """Regression: uploading the same file again deleted it from disk."""
    client, _, root = env
    _upload(client, "/books/upload", "a.pdf", b"same")
    r = _upload(client, "/books/upload", "a.pdf", b"same")
    assert r.json()["uploaded"][0]["duplicate"] is True
    assert (root / "books" / "a.pdf").read_bytes() == b"same"


def test_upload_never_overwrites(env):
    client, _, root = env
    _upload(client, "/books/upload", "a.pdf", b"first")
    assert _upload(client, "/books/upload", "a.pdf", b"second").status_code == 409
    assert (root / "books" / "a.pdf").read_bytes() == b"first"
    assert [p.name for p in (root / "books").iterdir()] == ["a.pdf"]


def test_library_book_can_be_added_to_a_subject(env):
    client, _, root = env
    _upload(client, "/books/upload", "a.pdf", b"book")
    client.post("/flash-cards/subjects", json={"name": "patologija"})
    r = _upload(client, "/flash-cards/subjects/patologija/files", "a.pdf", b"book")
    assert r.json()["uploaded"][0]["duplicate"] is False, r.text
    assert (root / "subjects" / "patologija" / "a.pdf").exists()


def test_imported_textbook_cannot_be_deleted(env):
    client, session, root = env
    _upload(client, "/books/upload", "a.pdf", b"book")
    listed = client.get("/books/").json()["books"][0]
    session.add(BookSection(book_hash=listed["content_hash"], book_name="a.pdf", chapter_no=1,
                            chapter_title="c", title="t", position=0, page_start=1, page_end=1,
                            text="x", page_offsets=[[0, 1]]))
    session.commit()
    assert client.delete(f"/books/{listed['id']}").status_code == 409
    assert client.delete("/books/?name=a.pdf").status_code == 409
    assert (root / "books" / "a.pdf").exists()


@pytest.mark.parametrize("headers,status", [
    ({}, 200),
    ({"origin": "http://testserver"}, 200),
    ({"origin": "https://evil.example"}, 403),
    ({"origin": "null"}, 403),
    ({"host": "evil.example"}, 400),
])
def test_only_the_app_itself_may_call(env, headers, status):
    client, _, _ = env
    assert client.get("/flash-cards/stats", headers=headers).status_code == status


def test_removed_card_keeps_history_and_can_be_restored(env):
    client, session, _ = env
    _add(session, 1)
    card = FlashCardsRepository(session).list_flash_cards("patologija")[0]
    assert client.post(f"/flash-cards/{card.id}/review", json={"rating": 3}).status_code == 200
    assert client.delete(f"/flash-cards/{card.id}").status_code == 204
    assert client.get("/flash-cards/by-ids", params={"ids": [card.id]}).json() == []
    assert session.query(ReviewLog).count() == 1
    [hidden] = client.get("/flash-cards/hidden", params={"subject": "patologija"}).json()
    assert hidden["status"] == "deleted"
    assert client.post(f"/flash-cards/{card.id}/restore").status_code == 204
    [back] = client.get("/flash-cards/by-ids", params={"ids": [card.id]}).json()
    assert back["reps"] == 1
