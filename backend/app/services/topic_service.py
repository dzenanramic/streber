"""Turn "napravi mi kartice za rak" into the book sections to make cards from."""

import re
from collections.abc import Callable
from dataclasses import dataclass

from sqlalchemy import select, text
from sqlalchemy.orm import Session

from ..clients.llm import chat_json
from ..models import BookSection, IndexedBook
from . import card_prompts as prompts

Search = Callable[[str, int, list[str]], list[int]]
# The model tends to answer "tuberculosis" with the whole Lung chapter.
ASKS_FOR_CHAPTER = re.compile(r"poglavlj|chapter|cijel|čitav", re.IGNORECASE)


def vector_search(db: Session, embed, table: str) -> Search:
    """Section ids of the chunks closest to a query, within the given books."""
    def search(query: str, top_k: int, book_hashes: list[str]) -> list[int]:
        [vector] = embed([query])
        rows = db.execute(
            text(
                f"SELECT (metadata_->>'section_id')::int FROM \"{table}\" "  # table name from settings
                "WHERE metadata_->>'section_id' IS NOT NULL "
                "AND metadata_->>'content_hash' = ANY(:books) "
                "ORDER BY embedding <=> CAST(:v AS vector) LIMIT :k"
            ),
            {"v": str(list(vector)), "k": top_k, "books": book_hashes},
        ).all()
        return [r[0] for r in rows]

    return search


def books_of(db: Session, subject: str) -> list[str]:
    """Content hashes of the textbooks imported for a subject."""
    imported = select(BookSection.book_hash)
    return list(db.scalars(
        select(IndexedBook.content_hash)
        .where(IndexedBook.subject == subject, IndexedBook.content_hash.in_(imported))
    ).all())


@dataclass
class TextbookScope:
    """Which textbook chunks a question about one subject may use."""

    subject: str
    own: list[str]  # content hashes of this subject's textbooks
    other: list[str]  # textbooks of other subjects, never searched
    english: bool  # a Bosnian textbook must not be searched in English


def textbook_scope(db: Session, subject: str) -> TextbookScope:
    own = books_of(db, subject)
    imported = select(BookSection.book_hash)
    everything = db.scalars(
        select(IndexedBook.content_hash).where(IndexedBook.content_hash.in_(imported))
    ).all()
    sample = " ".join(db.scalars(
        select(BookSection.text).where(BookSection.book_hash.in_(own)).limit(5)
    ).all())
    bosnian = sum(sample.count(c) for c in "čćšžđ") > len(sample) * 0.005
    return TextbookScope(subject, own, [h for h in everything if h not in own], not bosnian)


def subject_of(db: Session, section_ids: list[int]) -> str | None:
    """The one subject all these sections belong to, else None."""
    subjects = set(db.scalars(
        select(IndexedBook.subject)
        .join(BookSection, BookSection.book_hash == IndexedBook.content_hash)
        .where(BookSection.id.in_(section_ids))
    ).all())
    return subjects.pop() if len(subjects) == 1 else None


def chapter_list(db: Session, subject: str) -> list[dict]:
    """Chapters of the subject's textbooks. "id" is unique across books."""
    rows = db.scalars(
        select(BookSection).where(BookSection.book_hash.in_(books_of(db, subject)))
        .order_by(BookSection.book_name, BookSection.position)
    ).all()
    chapters: dict[tuple[str, int], dict] = {}
    for row in rows:
        chapter = chapters.setdefault((row.book_hash, row.chapter_no), {
            "id": len(chapters) + 1, "number": row.chapter_no, "title": row.chapter_title,
            "title_bs": row.chapter_title_bs or row.chapter_title, "book": row.book_name,
            "book_hash": row.book_hash,
            "section_ids": [],
        })
        chapter["section_ids"].append(row.id)
    return list(chapters.values())


def plan_topic(db: Session, request: str, search: Search, subject: str, llm=chat_json,
               may_ask: bool = True) -> dict:
    chapters = chapter_list(db, subject)
    if not chapters:
        return {"type": "not_imported", "subject": subject}
    plan = llm(prompts.TOPIC, {
        "request": request, "may_ask": may_ask, "subject": subject,
        "chapters": [{"number": c["id"], "title": c["title"], "book": c["book"]} for c in chapters],
    })
    if may_ask and plan.get("broad") and plan.get("options"):
        options = [{"label": str(o.get("label")), "request": str(o.get("request") or o.get("label"))}
                   for o in plan["options"] if o.get("label")][:5]
        return {"type": "choose", "question": str(plan.get("question") or "Na šta tačno misliš?"),
                "options": options}
    title = str(plan.get("title") or request)

    wanted = set(plan.get("chapter_numbers") or []) if ASKS_FOR_CHAPTER.search(request) else set()
    ids = [i for c in chapters if c["id"] in wanted for i in c["section_ids"]]
    if not ids:
        queries = [str(q) for q in plan.get("search_queries") or [] if q][:4] or [request]
        books = books_of(db, subject)
        candidates = list(dict.fromkeys(i for q in queries for i in search(q, 16, books)))
        rows = db.scalars(select(BookSection).where(BookSection.id.in_(candidates))
                          .order_by(BookSection.position)).all()
        picked = llm(prompts.SELECT, {
            "request": request, "queries": queries,
            "sections": [{"id": r.id, "title": f"{r.chapter_title} › {r.title}",
                          "start": r.text[:200]} for r in rows],
        })
        chosen = set(picked.get("ids") or [])
        ids = [r.id for r in rows if r.id in chosen]
    if not ids:
        return {"type": "not_covered", "title": title}
    return {"type": "sections", "title": title, "section_ids": ids}
