from datetime import datetime

from sqlalchemy import (
    JSON,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column

from ..database import Base


class BookSection(Base):
    """A heading-delimited piece of a textbook: the unit cards are made from."""

    __tablename__ = "book_sections"
    __table_args__ = (UniqueConstraint("book_hash", "position"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    book_hash: Mapped[str] = mapped_column(String(64), index=True)
    book_name: Mapped[str] = mapped_column(String)
    chapter_no: Mapped[int] = mapped_column(Integer)
    chapter_title: Mapped[str] = mapped_column(String)
    chapter_title_bs: Mapped[str | None] = mapped_column(String, nullable=True)
    title: Mapped[str] = mapped_column(String)
    position: Mapped[int] = mapped_column(Integer)
    page_start: Mapped[int] = mapped_column(Integer)
    page_end: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text)
    # [[character offset, pdf page], ...] so a quote can be traced to its page.
    page_offsets: Mapped[list] = mapped_column(JSON)
    facts_extracted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class CardFact(Base):
    __tablename__ = "card_facts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    section_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("book_sections.id", ondelete="CASCADE"), index=True
    )
    fact_en: Mapped[str] = mapped_column(String)
    quote_en: Mapped[str] = mapped_column(String)
    importance: Mapped[int] = mapped_column(Integer)
    page: Mapped[int | None] = mapped_column(Integer, nullable=True)
    status: Mapped[str] = mapped_column(String, default="pending", server_default="pending")
    drop_reason: Mapped[str | None] = mapped_column(String, nullable=True)
