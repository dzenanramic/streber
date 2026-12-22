"""Save imported sections and index them for chat and topic search."""

from datetime import UTC, datetime
from pathlib import Path

from llama_index.core import Document
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models import BookSection, IndexedBook
from .book_import import Section


def save_sections(db: Session, book: Path, digest: str, sections: list[Section],
                  titles_bs: dict[str, str] | None = None) -> list[BookSection]:
    """Idempotent: a book that is already saved is returned unchanged."""
    stmt = select(BookSection).where(BookSection.book_hash == digest).order_by(BookSection.position)
    existing = list(db.scalars(stmt).all())
    if existing:
        return existing
    rows = [
        BookSection(book_hash=digest, book_name=book.name, position=i,
                    chapter_title_bs=(titles_bs or {}).get(section.chapter_title), **vars(section))
        for i, section in enumerate(sections)
    ]
    db.add_all(rows)
    db.commit()
    return rows


def documents_for(rows: list[BookSection]) -> list[Document]:
    return [
        Document(
            text=f"{row.title}\n\n{row.text}",
            metadata={
                "file_name": row.book_name,
                "file_path": f"books/{row.book_name}",
                "content_hash": row.book_hash,
                "section_id": row.id,
                "chapter": f"{row.chapter_no}. {row.chapter_title}",
                "page": row.page_start,
            },
            excluded_embed_metadata_keys=["file_name", "file_path", "content_hash", "section_id", "page"],
            excluded_llm_metadata_keys=["file_path", "content_hash", "section_id"],
        )
        for row in rows
    ]


def mark_indexed(db: Session, book: Path, digest: str, chunk_count: int, subject: str) -> None:
    rel = f"books/{book.name}"
    row = db.query(IndexedBook).filter_by(file_path=rel).first()
    if row is None:
        row = IndexedBook(file_path=rel, file_name=book.name, content_hash=digest)
        db.add(row)
    row.content_hash = digest
    row.subject = subject
    row.size_bytes = book.stat().st_size
    row.chunk_count = chunk_count
    row.indexed_at = datetime.now(UTC)
    db.commit()
