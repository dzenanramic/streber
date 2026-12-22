from datetime import datetime

from sqlalchemy import JSON, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ..database import Base
from .book_section import BookSection


class CardProgress(Base):
    """One student's FSRS state for one card. No row = the card is new."""

    __tablename__ = "card_progress"

    card_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("flashcards.id", ondelete="CASCADE"), primary_key=True
    )
    state: Mapped[int] = mapped_column(Integer, default=1)
    step: Mapped[int | None] = mapped_column(Integer, nullable=True)
    stability: Mapped[float | None] = mapped_column(Float, nullable=True)
    difficulty: Mapped[float | None] = mapped_column(Float, nullable=True)
    reps: Mapped[int] = mapped_column(Integer, default=0)
    lapses: Mapped[int] = mapped_column(Integer, default=0)
    last_review: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True, index=True)
    first_reviewed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True, index=True
    )


class FlashCard(Base):
    __tablename__ = "flashcards"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    subject: Mapped[str] = mapped_column(String)
    question: Mapped[str] = mapped_column(String)
    answers: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    # Hash(subject|question) — dedup pri insertu (idempotentnost POST-a).
    content_hash: Mapped[str | None] = mapped_column(String, nullable=True, index=True)
    # active | paused (awaiting fact check) | reported (by the student)
    status: Mapped[str] = mapped_column(String, default="active", server_default="active")
    report_note: Mapped[str | None] = mapped_column(String, nullable=True)
    # Provenance, only for cards generated from a book.
    section_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("book_sections.id", ondelete="SET NULL"), nullable=True
    )
    page: Mapped[int | None] = mapped_column(Integer, nullable=True)
    # Where a past exam card is studied; book cards have this through section_id.
    chapter_book_hash: Mapped[str | None] = mapped_column(String, nullable=True)
    chapter_no: Mapped[int | None] = mapped_column(Integer, nullable=True)
    passage: Mapped[str | None] = mapped_column(String, nullable=True)
    quote_en: Mapped[str | None] = mapped_column(String, nullable=True)
    question_en: Mapped[str | None] = mapped_column(String, nullable=True)
    answer_en: Mapped[str | None] = mapped_column(String, nullable=True)
    importance: Mapped[int | None] = mapped_column(Integer, nullable=True)
    translator: Mapped[str | None] = mapped_column(String, nullable=True)
    embedding: Mapped[list[float] | None] = mapped_column(JSON, nullable=True, deferred=True)

    progress: Mapped[CardProgress | None] = relationship(
        lazy="joined", cascade="all, delete-orphan", passive_deletes=True
    )
    section: Mapped[BookSection | None] = relationship(lazy="selectin")

    @property
    def reps(self) -> int:
        return self.progress.reps if self.progress else 0

    @property
    def lapses(self) -> int:
        return self.progress.lapses if self.progress else 0

    @property
    def state(self) -> int:
        return self.progress.state if self.progress else 0

    @property
    def due_at(self) -> datetime | None:
        return self.progress.due_at if self.progress else None

    @property
    def stability(self) -> float | None:
        return self.progress.stability if self.progress else None

    @property
    def difficulty(self) -> float | None:
        return self.progress.difficulty if self.progress else None

    @property
    def source(self) -> str | None:
        if self.section is None:
            return None
        return f"poglavlje {self.section.chapter_no}"  # titles are English; cards are not
