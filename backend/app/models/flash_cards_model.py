from datetime import datetime

from sqlalchemy import JSON, DateTime, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from ..database import Base


class FlashCard(Base):
    __tablename__ = "flashcards"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    subject: Mapped[str] = mapped_column(String)
    question: Mapped[str] = mapped_column(String)
    answers: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    # Hash(subject|question) — dedup pri insertu (idempotentnost POST-a).
    content_hash: Mapped[str | None] = mapped_column(String, nullable=True, index=True)
    # FSRS state (nullable for legacy rows; due_at NULL = due immediately)
    stability: Mapped[float | None] = mapped_column(Float, nullable=True)
    difficulty: Mapped[float | None] = mapped_column(Float, nullable=True)
    elapsed_days: Mapped[int | None] = mapped_column(Integer, nullable=True)
    scheduled_days: Mapped[int | None] = mapped_column(Integer, nullable=True)
    reps: Mapped[int] = mapped_column(Integer, default=0)
    lapses: Mapped[int] = mapped_column(Integer, default=0)
    state: Mapped[int] = mapped_column(Integer, default=0)
    last_review: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True, index=True)
