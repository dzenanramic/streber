"""Testovi za P0 popravke flash kartica — sve vanjske granice mockovane."""

import json
from pathlib import Path

import pytest
from pydantic import ValidationError
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.clients.deepseek_client import parse_flash_card_payload
from app.database import Base
from app.models import FlashCard  # noqa: F401 — registruje tabelu
from app.repository.flash_cards_repository import FlashCardsRepository
from app.schemas.flash_cards_schema import (
    FlashCardIn,
    content_hash_of,
)
from app.services.flash_card_service import FlashCardService, chunk_text

# --- chunking ---------------------------------------------------------------

def test_chunk_text_short_is_single_chunk():
    assert chunk_text("kratak tekst") == ["kratak tekst"]


def test_chunk_text_respects_limit_and_keeps_words():
    text = "\n\n".join(f"Paragraf broj {i} sa dosta rijeci." for i in range(50))
    chunks = chunk_text(text, max_chars=200)
    assert len(chunks) > 1
    assert all(len(c) <= 200 for c in chunks)
    assert "Paragraf broj 0" in chunks[0]


def test_chunk_text_empty():
    assert chunk_text("") == []
    assert chunk_text("   \n\n  ") == []


# --- parsing fajlova --------------------------------------------------------

def test_doc_file_raises_clear_error():
    svc = FlashCardService()
    with pytest.raises(ValueError, match=r"\.doc.*nije podržan"):
        svc.parse_flash_card_questions(Path("moja patol.doc"))


def test_unknown_suffix_raises():
    svc = FlashCardService()
    with pytest.raises(ValueError, match="nepodržan format"):
        svc.parse_flash_card_questions(Path("biljeske.txt"))


# --- LLM payload ------------------------------------------------------------

def test_parse_payload_object_format():
    assert parse_flash_card_payload('{"cards": [{"question": "q"}]}') == {
        "cards": [{"question": "q"}]
    }


def test_parse_payload_legacy_array_format():
    assert parse_flash_card_payload('[{"question": "q"}]') == {
        "cards": [{"question": "q"}]
    }


def test_parse_payload_invalid_json_raises():
    with pytest.raises(ValueError, match="nije validan JSON"):
        parse_flash_card_payload("nije json uopste")


# --- validacija kartice -----------------------------------------------------

def test_valid_card_normalizes_open_question():
    card = FlashCardIn.model_validate({
        "subject": " patologija ",
        "question": "Sta je aterom?",
        # legacy MCQ polja iz starog formata se ignorišu
        "type": "vise_tacnih",
        "options": ["a", "b"],
        "correct_answers": "(3)",
        "answers": "aterom",
    })
    assert card.subject == "patologija"
    assert card.answers == ["aterom"]
    assert card.reference_answer == "aterom"
    assert not hasattr(card, "options")


def test_invalid_card_rejected():
    with pytest.raises(ValidationError):
        FlashCardIn.model_validate({"subject": "", "question": ""})


def test_content_hash_stable_and_normalized():
    assert content_hash_of("Patologija", "Sta je  aterom?") == content_hash_of(
        "patologija", "sta je aterom?"
    )


# --- servis: loš item ne ruši seriju ---------------------------------------

def test_get_cards_skips_invalid_items(monkeypatch):
    svc = FlashCardService()
    good = '{"subject":"patologija","question":"Sta je aterom?"}'
    bad = '{"subject":"","question":""}'
    monkeypatch.setattr(
        "app.services.flash_card_service.get_flash_card_response",
        lambda chunk: json.dumps({"cards": [json.loads(good), json.loads(bad)]}),
    )
    cards = svc.get_flash_card_answers("tekst pitanja")
    assert len(cards) == 1
    assert cards[0].question == "Sta je aterom?"


def test_get_cards_skips_unparseable_chunk(monkeypatch):
    svc = FlashCardService()
    monkeypatch.setattr(
        "app.services.flash_card_service.get_flash_card_response",
        lambda chunk: "slobodan tekst bez jsona",
    )
    assert svc.get_flash_card_answers("tekst pitanja") == []


# --- repo: dedup + paginacija ----------------------------------------------

@pytest.fixture()
def repo():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    yield FlashCardsRepository(db=session)
    session.close()


def _card(question="Sta je aterom?"):
    return FlashCardIn.model_validate(
        {"subject": "patologija", "question": question, "answers": ["referentni odgovor"]}
    )


def test_create_is_idempotent(repo):
    first = repo.create_flash_card(_card())
    second = repo.create_flash_card(_card())
    assert first is not None
    assert second is None
    assert len(repo.list_flash_cards("patologija", limit=100)) == 100  # manje kartica nego limit -> ciklusi ponavljanja


def test_list_pagination(repo):
    for i in range(5):
        repo.create_flash_card(_card(f"Pitanje {i}?"))
    page1 = repo.list_flash_cards("patologija", limit=2, offset=0, shuffle=False)
    page2 = repo.list_flash_cards("patologija", limit=2, offset=2, shuffle=False)
    assert len(page1) == 2
    assert len(page2) == 2
    assert page1[0].id != page2[0].id


# --- predmeti ---------------------------------------------------------------

from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.database import get_db
from app.dependencies.flash_card_dependencies import get_subject_service
from app.routers.flash_cards_router import router as fc_router
from app.services.subject_service import SubjectService, normalize_subject


def test_normalize_subject():
    assert normalize_subject("  PATOLOGIJA ") == "patologija"
    assert normalize_subject("Opšta hirurgija") == "opta_hirurgija"


def test_subject_status_and_require(tmp_path):
    svc = SubjectService(tmp_path)
    (tmp_path / "patologija").mkdir()
    (tmp_path / "patologija" / "skripta.docx").write_text("x")

    st = svc.status("patologija", card_counts={"patologija": 3})
    assert st["exists"] and st["has_books"] and st["ready"]

    st = svc.status("anatomija")
    assert not st["exists"] and not st["ready"]

    from fastapi import HTTPException
    with pytest.raises(HTTPException) as ei:
        svc.require_subject("anatomija")
    assert ei.value.status_code == 404

    (tmp_path / "anatomija").mkdir()
    with pytest.raises(HTTPException) as ei:
        svc.require_subject("anatomija")
    assert ei.value.status_code == 422

    (tmp_path / "anatomija" / "knjiga.docx").write_text("x")
    with pytest.raises(HTTPException) as ei:
        svc.require_subject("anatomija")
    assert ei.value.status_code == 422
    assert svc.require_subject("anatomija", require_cards=False) == "anatomija"


def test_create_subject(tmp_path):
    svc = SubjectService(tmp_path)
    assert svc.create_subject("Anatomija") == {
        "name": "anatomija", "path": str(tmp_path / "anatomija")}
    assert (tmp_path / "anatomija").is_dir()


@pytest.fixture()
def client(tmp_path):
    from sqlalchemy.pool import StaticPool
    engine = create_engine(
        "sqlite:///:memory:", connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    app = FastAPI()
    app.include_router(fc_router)

    def _db():
        yield session

    app.dependency_overrides[get_db] = _db
    app.dependency_overrides[get_subject_service] = lambda: SubjectService(tmp_path)
    yield TestClient(app), tmp_path, session
    session.close()


def test_subjects_api_flow(client):
    c, root, session = client
    (root / "patologija").mkdir()
    (root / "patologija" / "a.docx").write_text("x")
    repo = FlashCardsRepository(db=session)
    repo.create_flash_card(_card())

    r = c.get("/flash-cards/subjects")
    assert r.status_code == 200
    assert r.json()[0]["name"] == "patologija" and r.json()[0]["ready"] is True

    r = c.get("/flash-cards/?subject=anatomija")
    assert r.status_code == 404
    assert "ne postoji" in r.json()["detail"]

    r = c.post("/flash-cards/subjects", json={"name": "Anatomija"})
    assert r.status_code == 201 and r.json()["name"] == "anatomija"
    r = c.get("/flash-cards/?subject=anatomija")
    assert r.status_code == 422
    assert "nema knjiga" in r.json()["detail"]

    r = c.post("/flash-cards/subjects", json={"name": "anatomija"})
    assert r.status_code == 409

    r = c.get("/flash-cards/?subject=patologija")
    assert r.status_code == 200 and len(r.json()) == 10  # default limit 10, 1 kartica se ponavlja


# --- progress generator + SSE stream -----------------------------------------

from app.routers.flash_cards_router import iter_create_flash_cards


class _FakeBooks:
    def __init__(self, files):
        self._files = files
        self.route = Path("patologija")

    def list_books(self): return self._files


class _FakeCardsSvc:
    def parse_flash_card_questions(self, q):
        if q.name.endswith(".doc"):
            raise ValueError(f"{q.name}: .doc nije podržan")
        return "tekst"

    def get_flash_card_answers(self, text):
        return [FlashCardIn.model_validate(
            {"subject": "patologija", "question": f"Pitanje {i}?"})
            for i in range(2)]


def test_iter_create_reports_progress(tmp_path):
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    repo = FlashCardsRepository(db=session)
    files = [tmp_path / "a.docx", tmp_path / "b.doc"]
    events = list(iter_create_flash_cards(_FakeBooks(files), _FakeCardsSvc(), repo))
    assert events[0] == {"event": "start", "total_files": 2,
                          "files": ["a.docx", "b.doc"]}
    assert events[1]["event"] == "file" and events[1]["stage"] == "parsiranje"
    assert events[2]["status"] == "done" and events[2]["file_created"] == 2
    assert events[4]["status"] == "error" and ".doc" in events[4]["error"]
    done = events[-1]
    assert done["event"] == "done" and done["created"] == 2
    assert done["status"] == "partial" and len(done["errors"]) == 1
    assert "Kreirano 2 kartica" in done["message"]
    session.close()


def test_stream_endpoint(tmp_path):
    from app.dependencies.flash_card_dependencies import get_flash_card_services
    engine = create_engine(
        "sqlite:///:memory:", connect_args={"check_same_thread": False},
        poolclass=__import__("sqlalchemy.pool", fromlist=["StaticPool"]).StaticPool,
    )
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    app = FastAPI()
    app.include_router(fc_router)

    def _db():
        yield session

    app.dependency_overrides[get_db] = _db
    app.dependency_overrides[get_flash_card_services] = lambda: (
        _FakeBooks([tmp_path / "a.docx"]), _FakeCardsSvc())
    c = TestClient(app)
    r = c.post("/flash-cards/stream?subject=patologija")
    assert r.status_code == 200
    assert "text/event-stream" in r.headers["content-type"]
    assert '"event": "start"' in r.text
    assert '"event": "done"' in r.text
    assert "Kreirano 2 kartica" in r.text
    session.close()


def test_generator_forces_folder_subject(tmp_path):
    """LLM kaže 'pedijatrija', ali kartica mora završiti pod folderom."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    repo = FlashCardsRepository(db=session)

    class _WrongSubjectSvc(_FakeCardsSvc):
        def get_flash_card_answers(self, text):
            return [FlashCardIn.model_validate(
                {"subject": "Pedijatrija", "question": "Q?"})]

    books = _FakeBooks([tmp_path / "a.docx"])
    books.route = Path("farmakologija")
    list(iter_create_flash_cards(books, _WrongSubjectSvc(), repo))
    assert len(repo.list_flash_cards("farmakologija", limit=10)) == 10  # 1 kartica se ponavlja do limita
    assert repo.list_flash_cards("pedijatrija", limit=10) == []
    session.close()


# --- Jev evaluacija + glas ----------------------------------------------------

from app.clients.jev_client import JevClient, JevError, get_jev_client
from app.routers.voice_router import router as voice_router


class _FakeJev:
    async def evaluate_answer(self, question, reference_answer, user_answer):
        return {"probability": 0.92, "score": 5}


def test_evaluate_endpoint(client):
    c, _root, session = client
    card = FlashCardsRepository(db=session).create_flash_card(_card())
    app = c.app
    app.dependency_overrides[get_jev_client] = lambda: _FakeJev()
    r = c.post(f"/flash-cards/{card.id}/evaluate", json={"user_answer": "aterom je naslaga holesterola"})
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["is_correct"] is True
    assert body["probability"] == 0.92
    assert body["score"] == 5
    assert body["reference_answer"] == "referentni odgovor"
    r = c.post("/flash-cards/9999/evaluate", json={"user_answer": "x"})
    assert r.status_code == 404


def test_evaluate_jev_down_is_502(client):
    c, _root, session = client
    card = FlashCardsRepository(db=session).create_flash_card(_card())

    class _Down:
        async def evaluate_answer(self, *a):
            raise JevError("Jev evaluacija nije dostupna: boom")

    c.app.dependency_overrides[get_jev_client] = lambda: _Down()
    r = c.post(f"/flash-cards/{card.id}/evaluate", json={"user_answer": "x"})
    assert r.status_code == 502


def test_jev_client_parses_mocked_response(monkeypatch):
    import asyncio

    from app.clients import jev_client as jc

    seen = {}

    class FakeResp:
        def raise_for_status(self): pass
        def json(self):
            return {"answers": {"correct": {"noul": 0.73}, "quality": {"score": 4.2}}}

    class FakeAsyncClient:
        def __init__(self, *a, **k): pass
        async def __aenter__(self): return self
        async def __aexit__(self, *a): pass
        async def post(self, url, json=None, headers=None):
            seen["url"] = url; seen["json"] = json; seen["headers"] = headers
            return FakeResp()

    monkeypatch.setattr(jc.httpx, "AsyncClient", FakeAsyncClient)
    client = JevClient(api_key="test-key", base_url="https://api.typesafe.ai", model="jev-latest")
    out = asyncio.run(client.evaluate_answer("P?", "ref", "user"))
    assert out == {"probability": 0.73, "score": 4}
    assert seen["url"].endswith("/v1/systemone")
    assert seen["headers"]["Authorization"] == "Bearer test-key"
    assert seen["json"]["questions"]["correct"]["type"] == "noul"
    assert seen["json"]["questions"]["quality"]["type"] == "score"


def test_voice_transcribe_endpoint(monkeypatch):
    import app.routers.voice_router as vr
    monkeypatch.setattr(vr, "_transcribe", lambda data, suffix: "aterom je naslaga")
    app = FastAPI()
    app.include_router(voice_router)
    c = TestClient(app)
    r = c.post("/voice/transcribe", files={"audio": ("odgovor.webm", b"fake-audio", "audio/webm")})
    assert r.status_code == 200, r.text
    assert r.json() == {"text": "aterom je naslaga"}
    r = c.post("/voice/transcribe", files={"audio": ("odgovor.webm", b"", "audio/webm")})
    assert r.status_code == 422
