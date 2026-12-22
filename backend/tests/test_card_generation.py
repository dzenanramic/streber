import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.models import BookSection, CardFact, FlashCard, IndexedBook
from app.services import card_prompts as prompts
from app.services.card_generation import CardGenerator, quote_in, symbols_kept
from app.services.topic_service import chapter_list, plan_topic, subject_of

TEXT = "Caseous necrosis is typical of tuberculous infection. Granulomas enclose the debris. " * 3
QUOTE = "Caseous necrosis is typical of tuberculous infection."


@pytest.fixture()
def db():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    session.add(BookSection(book_hash="h", book_name="b.pdf", chapter_no=1, chapter_title="Lung",
                            title="Tuberculosis", position=0, page_start=474, page_end=475,
                            text=TEXT, page_offsets=[[0, 474]]))
    session.add(IndexedBook(file_path="books/b.pdf", file_name="b.pdf", content_hash="h",
                            subject="patologija"))
    session.commit()
    yield session
    session.close()


def embed(texts):
    """Identical text -> identical vector; anything else -> orthogonal enough."""
    return [[1.0 if (hash(t) % 997) == i else 0.0 for i in range(997)] for t in texts]


class FakeLLM:
    def __init__(self, facts, supported=True, translate=lambda s: "BS " + s):
        self.facts, self.supported, self.translate = facts, supported, translate
        self.calls = []

    def __call__(self, system, payload, provider="deepseek"):
        self.calls.append(system)
        if system == prompts.FACTS:
            return {"facts": self.facts}
        if system == prompts.WRITE:
            return {"cards": [{"id": f["id"], "question": f"Q {f['fact']}?", "answer": f["fact"]}
                              for f in payload["facts"]]}
        if system == prompts.CHECK:
            return {"results": [{"id": c["id"], "supported": self.supported} for c in payload["cards"]]}
        return {"cards": [{"id": c["id"], "question": self.translate(c["question"]),
                           "answer": self.translate(c["answer"]),
                           "passage": self.translate(c["passage"])} for c in payload["cards"]]}


def fact(name, quote=QUOTE, importance=3):
    return {"fact": name, "quote": quote, "importance": importance}


def run(db, llm, count=15):
    section = db.query(BookSection).one()
    return list(CardGenerator(db, embed, llm=llm).run("patologija", [section.id], count))


def test_card_keeps_its_source(db):
    done = run(db, FakeLLM([fact("A")]))[-1]
    assert (done["created"], done["sections_done"], done["more"]) == (1, 1, False)
    card = db.query(FlashCard).one()
    assert card.question == "BS Q A?" and card.question_en == "Q A?"
    assert card.page == 474 and card.passage == "BS " + QUOTE and card.quote_en == QUOTE


def test_invented_quote_never_becomes_a_card(db):
    done = run(db, FakeLLM([fact("A", quote="This sentence is nowhere in the textbook at all.")]))[-1]
    assert done["created"] == 0 and db.query(CardFact).count() == 0


def test_unsupported_card_is_dropped(db):
    assert run(db, FakeLLM([fact("A")], supported=False))[-1]["created"] == 0
    assert db.query(CardFact).one().status == "dropped"


def test_translation_that_changes_a_number_is_dropped(db):
    llm = FakeLLM([fact("CD4 below 200")], translate=lambda s: s.replace("200", "20"))
    assert run(db, llm)[-1]["created"] == 0
    assert not symbols_kept("≥ 70%", "≤ 70%")
    assert symbols_kept("1.5 cm", "1,5 cm")


def test_duplicates_are_removed_and_nothing_is_paid_twice(db):
    llm = FakeLLM([fact("A"), fact("A")])
    assert run(db, llm)[-1]["created"] == 1
    again = FakeLLM([fact("B")])
    assert run(db, again)[-1]["created"] == 0
    assert again.calls == []


def test_core_facts_first_and_more_later(db):
    llm = FakeLLM([fact("minor", importance=1), fact("core", importance=3)])
    assert run(db, llm, count=1)[-1]["more"] is True
    assert db.query(FlashCard).one().question_en == "Q core?"
    assert run(db, llm)[-1]["created"] == 1


def test_quote_matching_ignores_layout_only():
    assert quote_in("Caseous  necrosis is typical of tuberculous infection.", TEXT)
    assert not quote_in("Caseous necrosis is typical of fungal infection.", TEXT)
    assert not quote_in("Caseous", TEXT)


def test_topic_planning(db):
    section = db.query(BookSection).one()

    def llm(system, payload, provider="deepseek"):
        if system == prompts.TOPIC:
            broad = payload["request"] == "rak"
            return {"broad": broad and payload["may_ask"], "options": [{"label": "Rak pluća"}],
                    "search_queries": ["tb"], "title": "TB"}
        return {"ids": [] if payload["request"] == "astronomija" else [section.id]}

    def search(query, k, books):
        return [section.id]

    assert plan_topic(db, "rak", search, "patologija", llm=llm)["type"] == "choose"
    assert plan_topic(db, "tuberkuloza", search, "patologija", llm=llm)["section_ids"] == [section.id]
    assert plan_topic(db, "astronomija", search, "patologija", llm=llm)["type"] == "not_covered"


def test_a_topic_is_not_widened_to_its_whole_chapter(db):
    def llm(system, payload, provider="deepseek"):
        return {"chapter_numbers": [1]} if system == prompts.TOPIC else {"ids": []}

    section = db.query(BookSection).one()
    nothing = lambda q, k, books: []
    assert plan_topic(db, "kartice za tuberkulozu", nothing, "patologija", llm=llm)["type"] == "not_covered"
    assert plan_topic(db, "poglavlje pluća", nothing, "patologija", llm=llm)["section_ids"] == [section.id]


def test_nothing_imported():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    assert plan_topic(session, "x", lambda q, k, books: [], "patologija", llm=None)["type"] == "not_imported"


def test_each_subject_sees_only_its_own_textbooks(db):
    db.add(BookSection(book_hash="f", book_name="pharm.pdf", chapter_no=1, chapter_title="Drugs",
                       chapter_title_bs="Lijekovi", title="Beta blockers", position=0, page_start=1,
                       page_end=2, text=TEXT, page_offsets=[[0, 1]]))
    db.add(IndexedBook(file_path="books/pharm.pdf", file_name="pharm.pdf", content_hash="f",
                       subject="farmakologija"))
    db.commit()
    assert [c["title_bs"] for c in chapter_list(db, "farmakologija")] == ["Lijekovi"]
    assert [c["title"] for c in chapter_list(db, "patologija")] == ["Lung"]
    assert chapter_list(db, "anatomija") == []
    ids = [s.id for s in db.query(BookSection).order_by(BookSection.id)]
    assert subject_of(db, ids[1:]) == "farmakologija"
    assert subject_of(db, ids) is None  # never mix subjects in one run
