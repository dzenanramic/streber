from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.database import Base
from app.models import BookSection, FlashCard
from app.repository.flash_cards_repository import FlashCardsRepository


def test_chapter_practice_has_book_cards_and_tagged_exam_cards():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        sections = [BookSection(book_hash="h", book_name="b.pdf", position=n, chapter_no=n,
                                chapter_title="c", title="t", page_start=1, page_end=1,
                                text="x", page_offsets=[]) for n in (1, 2)]
        db.add_all(sections)
        db.flush()
        card = {"subject": "patologija", "answers": ["a"]}
        db.add_all([
            FlashCard(question="from book", section_id=sections[0].id, **card),
            FlashCard(question="exam", chapter_book_hash="h", chapter_no=1, **card),
            FlashCard(question="other chapter", chapter_book_hash="h", chapter_no=2, **card),
            FlashCard(question="paused", chapter_book_hash="h", chapter_no=1, status="paused", **card),
            FlashCard(question="untagged", **card),
        ])
        db.commit()
        repo = FlashCardsRepository(db)

        found = repo.chapter_cards(sections[0].id, 10)

        assert {c.question for c in found} == {"from book", "exam"}
        assert repo.chapter_counts() == {("h", 1): 2, ("h", 2): 1}
