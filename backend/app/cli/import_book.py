"""Import a textbook by chapter.

    python -m app.cli.import_book list   BOOK.pdf            # free: show chapters
    python -m app.cli.import_book import BOOK.pdf --subject farmakologija --confirm
"""

import argparse
import sys
from pathlib import Path

from sqlalchemy import inspect

from ..clients.llm import LLMError, chat_json
from ..database import SessionLocal
from ..dependencies.embed_dependencies import get_embed_model
from ..services.book_import import read_book
from ..services.book_service import file_sha256
from ..services.book_store import documents_for, mark_indexed, save_sections
from ..services.subject_service import normalize_subject

TITLES = """Translate these medical textbook chapter titles to Bosnian (ijekavian, Latin script).
Return JSON: {"titles": [...]} with the same length and order."""


def translate_titles(titles: list[str]) -> dict[str, str]:
    """Bosnian chapter names for the picker; the English ones remain if this fails."""
    try:
        data = chat_json(TITLES, {"titles": titles})
    except LLMError as exc:
        print(f"Chapter names stay in English: {exc}", file=sys.stderr)
        return {}
    translated = data.get("titles") or []
    if len(translated) != len(titles):
        return {}
    return dict(zip(titles, map(str, translated), strict=True))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["list", "import"])
    parser.add_argument("book", type=Path)
    parser.add_argument("--subject", help="subject the textbook belongs to; needed for import")
    parser.add_argument("--chapters", help="comma separated numbers; default all")
    parser.add_argument("--confirm", action="store_true", help="you have checked the chapter list")
    args = parser.parse_args(argv)
    only = {int(n) for n in args.chapters.split(",")} if args.chapters else None

    chapters, sections = read_book(args.book, only)
    if not sections:
        print("No chapters found: this PDF needs a table of contents and selectable text.",
              file=sys.stderr)
        return 1
    for c in chapters:
        if only and c.number not in only:
            continue
        mine = [s for s in sections if s.chapter_no == c.number]
        print(f"{c.number:>2}. {c.title:<55} str. {c.page_start:>3}-{c.page_end:<3} "
              f"{len(mine):>3} sekcija")
    chars = sum(len(s.text) for s in sections)
    print(f"\n{len(sections)} sections, {chars:,} characters (about {chars // 4:,} tokens to embed)")

    if args.command == "list":
        return 0
    if only:
        print("Import takes the whole book; --chapters is only for 'list'.", file=sys.stderr)
        return 2
    subject = normalize_subject(args.subject or "")
    if not subject:
        print("Say which subject this textbook belongs to: --subject NAME", file=sys.stderr)
        return 2
    if not args.confirm:
        print("Check the chapter list above, then run again with --confirm.", file=sys.stderr)
        return 2

    digest = file_sha256(args.book)
    with SessionLocal() as db:
        rows = save_sections(db, args.book, digest, sections,
                             translate_titles([c.title for c in chapters]))
        print(f"Saved {len(rows)} sections. Indexing...")
        from ..config import get_settings
        from ..repository.book_repository import BookRepository

        repo = BookRepository(settings=get_settings(), embed_model=get_embed_model())
        from sqlalchemy import text

        # A book uploaded through the app was already indexed whole: replace that.
        if inspect(db.get_bind()).has_table(repo.physical_table):
            db.execute(text(f"DELETE FROM \"{repo.physical_table}\" WHERE metadata_->>'content_hash' = :h "
                            "AND metadata_->>'section_id' IS NULL"), {"h": digest})
            db.commit()
        documents = documents_for(rows)
        for i in range(0, len(documents), 50):
            repo.create_index(documents[i:i + 50])  # already-stored chunks are skipped
            print(f"  {min(i + 50, len(documents))}/{len(documents)}")
        count = db.execute(
            text(f"SELECT count(*) FROM \"{repo.physical_table}\" WHERE metadata_->>'content_hash' = :h"),
            {"h": digest},
        ).scalar()
        mark_indexed(db, args.book, digest, count or 0, subject)
        print(f"Done: {count} chunks indexed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
