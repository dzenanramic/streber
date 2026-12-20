"""Testovi za skriptu convert_to_open_questions (bez DB-a i mreže)."""

import importlib.util
import json
from pathlib import Path

import pytest

_SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "convert_to_open_questions.py"
_spec = importlib.util.spec_from_file_location("convert_to_open_questions", _SCRIPT)
mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mod)


# --- needs_conversion --------------------------------------------------------

def test_open_card_with_answer_needs_no_conversion():
    assert mod.needs_conversion({"type": "otvoreno", "options": [], "answers": ["a"]}) is False


def test_mcq_needs_conversion():
    assert mod.needs_conversion({"type": "vise_tacnih", "options": ["a", "b"], "answers": []}) is True
    assert mod.needs_conversion({"type": "jedan_tacan", "options": ["a"], "answers": ["a"]}) is True


def test_true_false_and_fill_in_need_conversion():
    assert mod.needs_conversion({"type": "tacno_netacno", "options": [], "answers": ["tačno"]}) is True
    assert mod.needs_conversion({"type": "dopuna", "options": [], "answers": ["x"]}) is True


def test_empty_answers_need_conversion_even_when_open():
    assert mod.needs_conversion({"type": "otvoreno", "options": [], "answers": []}) is True
    assert mod.needs_conversion({"type": "otvoreno", "options": None, "answers": None}) is True


def test_missing_legacy_columns_still_works():
    # Kad kolone više ne postoje, row ih nema — važi samo provjera answers.
    assert mod.needs_conversion({"answers": ["odgovor"]}) is False
    assert mod.needs_conversion({"answers": []}) is True


# --- parse_rewrite -----------------------------------------------------------

def test_parse_rewrite_plain_json():
    assert mod.parse_rewrite('{"question": "Šta je X?", "answer": "X je Y."}') == {
        "question": "Šta je X?", "answer": "X je Y."}


def test_parse_rewrite_fenced_json():
    out = mod.parse_rewrite('```json\n{"question": "Q?", "answer": "A."}\n```')
    assert out == {"question": "Q?", "answer": "A."}


def test_parse_rewrite_invalid_raises():
    with pytest.raises(ValueError):
        mod.parse_rewrite("nije json")
    with pytest.raises(ValueError):
        mod.parse_rewrite('["niz"]')


def test_parse_rewrite_missing_fields_default_empty():
    assert mod.parse_rewrite('{"question": "Q?"}') == {"question": "Q?", "answer": ""}


# --- build_rewrite_payload ---------------------------------------------------

def test_payload_includes_options_and_correct_answers():
    payload = mod.build_rewrite_payload({
        "question": "Koji od sljedećih je uzrok X?", "type": "vise_tacnih",
        "options": ["a", "b"], "correct_answers": "(1)", "answers": [],
    })
    assert "Koji od sljedećih je uzrok X?" in payload
    assert '"a"' in payload and "(1)" in payload


# --- convert_card (mockovani DB + LLM) ---------------------------------------

class _FakeDB:
    def __init__(self):
        self.executed = []
        self.committed = 0

    def execute(self, stmt, params=None):
        self.executed.append((str(stmt), params))
        return self

    def scalar(self, *a, **k):
        return None  # hash_taken -> False

    def commit(self):
        self.committed += 1

    def connection(self):
        return None  # _columns radi preko inspect(None) -> pada; vidi dolje


def test_convert_card_uses_llm_and_commits(monkeypatch):
    db = _FakeDB()
    # _columns u convert_card poziva inspect(engine) — mockuj da nema legacy kolona.
    monkeypatch.setattr(mod, "_columns", lambda conn: set())
    row = {"id": 7, "subject": "patologija", "question": "Koji od sljedećih je aterom?",
           "type": "jedan_tacan", "options": ["naslaga", "x"], "correct_answers": "(1)",
           "answers": []}
    status = mod.convert_card(
        db, row, dry_run=False,
        rewrite=lambda r: {"question": "Šta je aterom?", "answer": "Naslaga holesterola."},
        rag_fallback=lambda q: "RAG odgovor",
    )
    assert status == "converted"
    update_stmt, params = db.executed[0]
    assert "UPDATE flashcards SET question" in update_stmt
    assert params["q"] == "Šta je aterom?"
    assert json.loads(params["a"]) == ["Naslaga holesterola."]
    assert db.committed == 1


def test_convert_card_dry_run_writes_nothing(monkeypatch):
    db = _FakeDB()
    monkeypatch.setattr(mod, "_columns", lambda conn: set())
    row = {"id": 1, "subject": "s", "question": "Q?", "answers": []}
    status = mod.convert_card(db, row, dry_run=True,
                               rewrite=lambda r: {"question": "Q2?", "answer": "A."})
    assert status == "dry-run"
    assert db.committed == 0


def test_convert_card_fallbacks_to_existing_answer_then_rag(monkeypatch):
    db = _FakeDB()
    monkeypatch.setattr(mod, "_columns", lambda conn: set())
    monkeypatch.setattr(mod, "hash_taken", lambda db_, h, i: False)
    row = {"id": 2, "subject": "s", "question": "Q?", "answers": ["postojeći"]}
    mod.convert_card(db, row, dry_run=False,
                     rewrite=lambda r: {"question": "Q2?", "answer": ""},
                     rag_fallback=lambda q: "rag")
    assert json.loads(db.executed[0][1]["a"]) == ["postojeći"]

    db2 = _FakeDB()
    row2 = {"id": 3, "subject": "s", "question": "Q?", "answers": []}
    mod.convert_card(db2, row2, dry_run=False,
                     rewrite=lambda r: {"question": "Q2?", "answer": ""},
                     rag_fallback=lambda q: "iz RAG-a")
    assert json.loads(db2.executed[0][1]["a"]) == ["iz RAG-a"]


def test_convert_card_skips_on_rag_refusal(monkeypatch):
    db = _FakeDB()
    monkeypatch.setattr(mod, "_columns", lambda conn: set())
    row = {"id": 9, "subject": "s", "question": "Q?", "answers": []}
    status = mod.convert_card(
        db, row, dry_run=False,
        rewrite=lambda r: {"question": "Q2?", "answer": ""},
        rag_fallback=lambda q: "Na osnovu dostupnih podataka ne mogu odgovoriti na to pitanje.")
    assert status == "skipped"
    assert db.committed == 0


def test_convert_card_skips_when_no_answer_available(monkeypatch):
    db = _FakeDB()
    monkeypatch.setattr(mod, "_columns", lambda conn: set())
    row = {"id": 4, "subject": "s", "question": "Q?", "answers": []}
    status = mod.convert_card(db, row, dry_run=False,
                               rewrite=lambda r: {"question": "Q2?", "answer": ""},
                               rag_fallback=lambda q: "")
    assert status == "skipped"
    assert db.committed == 0
