from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..models import FlashCard
from ..schemas.flash_cards_schema import FlashCardIn, content_hash_of


class FlashCardsRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_flash_card(self, flash_card: FlashCardIn) -> FlashCard | None:
        """Umetni karticu. Ako ista (subject, question) već postoji —
        vrati None (dedup, idempotentnost POST-a)."""
        card_hash = content_hash_of(flash_card.subject, flash_card.question)
        exists = self.db.scalar(
            select(FlashCard.id).where(FlashCard.content_hash == card_hash).limit(1)
        )
        if exists is not None:
            return None

        flash_card_item = FlashCard(
            subject=flash_card.subject,
            question=flash_card.question,
            type=flash_card.type,
            options=flash_card.options,
            correct_answers=flash_card.correct_answers,
            answers=flash_card.answers,
            content_hash=card_hash,
        )
        self.db.add(flash_card_item)
        self.db.commit()
        self.db.refresh(flash_card_item)
        return flash_card_item

    def subject_counts(self) -> dict[str, int]:
        """{subject: broj kartica} — za status predmeta."""
        rows = self.db.execute(
            select(FlashCard.subject, func.count(FlashCard.id)).group_by(FlashCard.subject)
        ).all()
        return {subject: count for subject, count in rows}

    def list_flash_cards(
        self, subject: str, limit: int = 10, offset: int = 0, shuffle: bool = True
    ) -> list[FlashCard]:
        stmt = select(FlashCard).where(FlashCard.subject == subject)
        if shuffle:
            stmt = stmt.order_by(func.random())
        else:
            stmt = stmt.order_by(FlashCard.id)
        stmt = stmt.offset(offset).limit(limit)
        return list(self.db.scalars(stmt).all())
