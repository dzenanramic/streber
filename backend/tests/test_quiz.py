from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.models import CardProgress
from app.repository.flash_cards_repository import FlashCardsRepository
from app.schemas.flash_cards_schema import FlashCardIn
from app.services import quiz_service as quiz


@pytest.fixture()
def db():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    repo = FlashCardsRepository(session)
    for subject, n in (("patologija", 15), ("farmakologija", 1)):
        for i in range(n):
            repo.create_flash_card(FlashCardIn(subject=subject, question=f"{subject} {i}?", answers=["a"]))
    yield session
    session.close()


def llm(parts, ids=()):
    def call(system, payload, provider="deepseek"):
        return {"parts": parts} if system == quiz.PARSE else {"ids": list(ids)}
    return call


def build(db, fake):
    return quiz.build_quiz(db, "x", ["patologija", "farmakologija"], "patologija", llm=fake)


def test_counts_per_subject_and_shortage_is_reported(db):
    result = build(db, llm([{"subject": "patologija", "count": 10},
                            {"subject": "farmakologija", "count": 2}]))
    assert [p["found"] for p in result["parts"]] == [10, 1]
    ids = [c["id"] for c in result["cards"]]
    assert len(ids) == 11 == len(set(ids))


def test_due_cards_come_first_and_paused_ones_never(db):
    repo = FlashCardsRepository(db)
    due, paused = repo.get_flash_card(15), repo.get_flash_card(1)
    db.add(CardProgress(card_id=due.id, state=2, due_at=datetime.now(UTC) - timedelta(days=1)))
    paused.status = "paused"
    db.commit()
    picked = quiz.pick_cards(db, "patologija", 50)
    assert picked[0].id == due.id
    assert len(picked) == 14 and paused not in picked


def test_topic_only_uses_cards_picked_for_it(db):
    result = build(db, llm([{"subject": "patologija", "count": 5, "topic": "TBC"}], ids=[3, 4, 999]))
    assert sorted(c["id"] for c in result["cards"]) == [3, 4]
    assert result["parts"][0]["found"] == 2


def test_unclear_request_falls_back_to_the_current_subject(db):
    result = build(db, llm([]))
    assert result["parts"] == [{"subject": "patologija", "count": 10, "topic": None, "found": 10}]
