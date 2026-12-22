from datetime import UTC, datetime
from zoneinfo import ZoneInfo

from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from ..models import BookSection, CardProgress, FlashCard, IndexedBook, ReviewLog
from ..schemas.flash_cards_schema import FlashCardIn, content_hash_of
from ..services.fsrs_service import apply_rating

ACTIVE = "active"
# Removed by the student or a cleanup. The row stays so it can be brought back.
DELETED = "deleted"


def start_of_day(tz: str, now: datetime | None = None) -> datetime:
    local = (now or datetime.now(UTC)).astimezone(ZoneInfo(tz))
    return local.replace(hour=0, minute=0, second=0, microsecond=0).astimezone(UTC)


class FlashCardsRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_flash_card(self, flash_card: FlashCardIn, **provenance) -> FlashCard | None:
        """Umetni karticu. Ako ista (subject, question) već postoji —
        vrati None (dedup, idempotentnost POST-a)."""
        card_hash = content_hash_of(flash_card.subject, flash_card.question)
        exists = self.db.scalar(
            select(FlashCard.id).where(FlashCard.content_hash == card_hash).limit(1)
        )
        if exists is not None:
            return None

        card = FlashCard(
            subject=flash_card.subject,
            question=flash_card.question,
            answers=flash_card.answers,
            content_hash=card_hash,
            **provenance,
        )
        self.db.add(card)
        self.db.commit()
        self.db.refresh(card)
        return card

    def textbook_subjects(self) -> set[str]:
        """Subjects that have a textbook imported by chapter."""
        stmt = (select(IndexedBook.subject).distinct()
                .where(IndexedBook.subject.is_not(None),
                       IndexedBook.content_hash.in_(select(BookSection.book_hash))))
        return {s for s in self.db.scalars(stmt).all() if s}

    def subject_counts(self) -> dict[str, int]:
        """{subject: broj aktivnih kartica} — za status predmeta."""
        rows = self.db.execute(
            select(FlashCard.subject, func.count(FlashCard.id))
            .where(FlashCard.status == ACTIVE)
            .group_by(FlashCard.subject)
        ).all()
        return {subject: count for subject, count in rows}

    def list_flash_cards(
        self, subject: str, limit: int = 10, offset: int = 0, shuffle: bool = True
    ) -> list[FlashCard]:
        """Never repeats a card to fill the requested number."""
        stmt = select(FlashCard).where(FlashCard.subject == subject, FlashCard.status == ACTIVE)
        stmt = stmt.order_by(func.random() if shuffle else FlashCard.id)
        return list(self.db.scalars(stmt.offset(offset).limit(limit)).all())

    def chapter_cards(self, section_id: int, limit: int) -> list[FlashCard]:
        """Every card of the chapter the section is in: due, then new, then the rest."""
        section = self.db.get(BookSection, section_id)
        if section is None:
            return []
        in_chapter = select(BookSection.id).where(
            BookSection.book_hash == section.book_hash, BookSection.chapter_no == section.chapter_no)
        cards = list(self.db.scalars(select(FlashCard).where(
            FlashCard.status == ACTIVE,
            or_(FlashCard.section_id.in_(in_chapter),
                (FlashCard.chapter_book_hash == section.book_hash)
                & (FlashCard.chapter_no == section.chapter_no)),
        ).order_by(func.random())).all())
        now = datetime.now(UTC)

        def rank(card: FlashCard) -> tuple[int, float]:
            if card.due_at is None:
                return 1, 0.0
            due = card.due_at if card.due_at.tzinfo else card.due_at.replace(tzinfo=UTC)
            return (0 if due <= now else 2), due.timestamp()

        return sorted(cards, key=rank)[:limit]

    def chapter_counts(self) -> dict[tuple[str, int], int]:
        """{(book hash, chapter number): active cards}."""
        book = func.coalesce(BookSection.book_hash, FlashCard.chapter_book_hash)
        number = func.coalesce(BookSection.chapter_no, FlashCard.chapter_no)
        stmt = (select(book, number, func.count(FlashCard.id))
                .outerjoin(BookSection, BookSection.id == FlashCard.section_id)
                .where(FlashCard.status == ACTIVE, book.is_not(None))
                .group_by(book, number))
        return {(b, n): c for b, n, c in self.db.execute(stmt).all() if b is not None}

    def cards_by_ids(self, ids: list[int]) -> list[FlashCard]:
        stmt = select(FlashCard).where(FlashCard.id.in_(ids), FlashCard.status == ACTIVE)
        found = {c.id: c for c in self.db.scalars(stmt).all()}
        return [found[i] for i in ids if i in found]

    def due_flash_cards(self, subject=None, limit=20, now=None) -> list[FlashCard]:
        """Only cards already studied whose review time has come."""
        stmt = (
            select(FlashCard)
            .join(CardProgress, CardProgress.card_id == FlashCard.id)
            .where(FlashCard.status == ACTIVE, CardProgress.due_at <= (now or datetime.now(UTC)))
            .order_by(CardProgress.due_at)
        )
        if subject:
            stmt = stmt.where(FlashCard.subject == subject)
        return list(self.db.scalars(stmt.limit(limit)).all())

    def introduced_since(self, since: datetime, subject=None) -> int:
        stmt = (
            select(func.count(CardProgress.card_id))
            .join(FlashCard, FlashCard.id == CardProgress.card_id)
            .where(CardProgress.first_reviewed_at >= since)
        )
        if subject:
            stmt = stmt.where(FlashCard.subject == subject)
        return self.db.scalar(stmt) or 0

    def _new_cards(self, subject):
        stmt = (
            select(FlashCard)
            .outerjoin(CardProgress, CardProgress.card_id == FlashCard.id)
            .where(CardProgress.card_id.is_(None), FlashCard.status == ACTIVE)
        )
        if subject:
            stmt = stmt.where(FlashCard.subject == subject)
        return stmt

    def session(self, subject: str, limit: int, new_per_day: int, tz: str) -> list[FlashCard]:
        """Daily practice: due reviews first, then today's share of new cards."""
        cards = self.due_flash_cards(subject=subject, limit=limit)
        new_left = max(0, new_per_day - self.introduced_since(start_of_day(tz), subject))
        room = min(limit - len(cards), new_left)
        if room > 0:
            stmt = self._new_cards(subject).order_by(func.random()).limit(room)
            cards += list(self.db.scalars(stmt).all())
        return cards

    def get_flash_card(self, card_id: int) -> FlashCard | None:
        return self.db.get(FlashCard, card_id)

    def update_flash_card(self, card, **kw):
        for k, v in kw.items():
            if v is not None:
                setattr(card, k, v)
        card.content_hash = content_hash_of(card.subject, card.question)
        self.db.commit()
        self.db.refresh(card)
        return card

    def delete_flash_card(self, card):
        """Hide, never erase: the review history belongs to the student."""
        card.status = DELETED
        self.db.commit()

    def hidden_cards(self, subject: str) -> list[FlashCard]:
        stmt = (select(FlashCard)
                .where(FlashCard.subject == subject, FlashCard.status != ACTIVE)
                .order_by(FlashCard.id))
        return list(self.db.scalars(stmt).all())

    def restore(self, card: FlashCard) -> None:
        card.status = ACTIVE
        card.report_note = None
        self.db.commit()

    def report(self, card: FlashCard, note: str | None):
        card.status = "reported"
        card.report_note = note
        self.db.commit()

    def review(self, card: FlashCard, rating: int, retention: float, **log) -> CardProgress:
        """Schedule the card and log the review in one transaction."""
        progress = card.progress
        if progress is None:
            progress = card.progress = CardProgress(card_id=card.id, state=1, reps=0, lapses=0)
        apply_rating(progress, rating, retention=retention)
        self.db.add(ReviewLog(card_id=card.id, rating=rating, **log))
        self.db.commit()
        return progress

    def stats(self, subject, new_per_day: int, tz: str) -> dict:
        now = datetime.now(UTC)
        total = select(func.count(FlashCard.id)).where(FlashCard.status == ACTIVE)
        due = (
            select(func.count(FlashCard.id))
            .join(CardProgress, CardProgress.card_id == FlashCard.id)
            .where(FlashCard.status == ACTIVE, CardProgress.due_at <= now)
        )
        reviews = select(func.count(ReviewLog.id)).join(FlashCard, ReviewLog.card_id == FlashCard.id)
        if subject:
            total = total.where(FlashCard.subject == subject)
            due = due.where(FlashCard.subject == subject)
            reviews = reviews.where(FlashCard.subject == subject)
        new = self.db.scalar(
            select(func.count()).select_from(self._new_cards(subject).subquery())
        ) or 0
        left = max(0, new_per_day - self.introduced_since(start_of_day(tz, now), subject))
        return {
            "total": self.db.scalar(total) or 0,
            "due": self.db.scalar(due) or 0,
            "reviews": self.db.scalar(reviews) or 0,
            "new": new,
            "new_today": min(left, new),
        }
