import random
from datetime import UTC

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
        if not shuffle:
            stmt = stmt.offset(offset).limit(limit)
            return list(self.db.scalars(stmt).all())
        # Vježba: uvijek vrati tačno `limit` kartica. Ako ih ima manje
        # od traženog broja, ponovi ciklus (svaki put drugačije izmiješan)
        # dok se serija ne popuni.
        rows = list(self.db.scalars(stmt).all())
        if not rows:
            return []
        result: list[FlashCard] = []
        while len(result) < offset + limit:
            cycle = list(rows)
            random.shuffle(cycle)
            result.extend(cycle)
        return result[offset:offset + limit]

    def get_flash_card(self, card_id: int) -> FlashCard | None:
        return self.db.get(FlashCard, card_id)

    def update_flash_card(self, card, **kw):
        for k,v in kw.items():
            if v is not None: setattr(card,k,v)
        self.db.commit(); self.db.refresh(card); return card
    def delete_flash_card(self, card):
        self.db.delete(card); self.db.commit()
    def add_review_log(self, **kw):
        from ..models.review_log import ReviewLog
        ReviewLog.__table__.create(bind=self.db.get_bind(),checkfirst=True)
        log=ReviewLog(**kw); self.db.add(log); self.db.commit(); return log
    def due_flash_cards(self, subject=None, limit=20):
        from datetime import datetime
        now=datetime.now(UTC)
        from sqlalchemy import or_
        stmt=select(FlashCard).where(or_(FlashCard.due_at.is_(None), FlashCard.due_at<=now)).order_by(FlashCard.due_at.asc().nullsfirst())
        if subject: stmt=stmt.where(FlashCard.subject==subject)
        return list(self.db.scalars(stmt.limit(limit)).all())
    def stats(self, subject=None):
        from ..models.review_log import ReviewLog
        q=select(func.count(FlashCard.id))
        from datetime import datetime
        now=datetime.now(UTC)
        from sqlalchemy import or_
        if subject: q=q.where(FlashCard.subject==subject)
        total=self.db.scalar(q) or 0
        due_q=select(func.count(FlashCard.id)).where(or_(FlashCard.due_at.is_(None),FlashCard.due_at<=now))
        if subject: due_q=due_q.where(FlashCard.subject==subject)
        rev_q=select(func.count(ReviewLog.id))
        # review_logs has no subject; approximate via card join when filtered
        if subject:
            rev_q=rev_q.join(FlashCard,ReviewLog.card_id==FlashCard.id).where(FlashCard.subject==subject)
        return {"total":total,"due":self.db.scalar(due_q) or 0,"reviews":self.db.scalar(rev_q) or 0,"new":self.db.scalar(select(func.count(FlashCard.id)).where(FlashCard.reps==0)) or 0}
