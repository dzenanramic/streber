"""File past exam cards under a textbook chapter, so a chapter can be practised.

    python -m app.cli.tag_cards --subject patologija            # show, change nothing
    python -m app.cli.tag_cards --subject patologija --confirm

Only cards without a chapter are looked at, so it is safe to run again.
The cards keep section_id empty: they are still past exam questions.
"""

import argparse
from collections import Counter

from sqlalchemy import select

from ..clients.llm import chat_json
from ..config import get_settings
from ..database import SessionLocal
from ..dependencies.embed_dependencies import get_embed_model
from ..models import BookSection, FlashCard
from ..services.subject_service import normalize_subject
from ..services.topic_service import books_of, chapter_list, vector_search

PROMPT = """Input JSON: {"chapters": [{"number","title"}], "cards": [{"id","question","answer",
"nearby_sections"}]}. The cards are in Bosnian, the chapters are those of the textbook.
For each card choose the one chapter where a student would study its topic. nearby_sections are
search hits and may be irrelevant. Use null if no chapter covers the topic.
Return JSON: {"items": [{"id": <card id>, "chapter": <chapter number or null>}]}."""
BATCH = 15


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--subject", required=True)
    parser.add_argument("--confirm", action="store_true", help="save the chapters")
    args = parser.parse_args(argv)
    subject = normalize_subject(args.subject)

    with SessionLocal() as db:
        chapters = {c["id"]: c for c in chapter_list(db, subject)}
        cards = list(db.scalars(select(FlashCard).where(
            FlashCard.subject == subject, FlashCard.section_id.is_(None),
            FlashCard.chapter_no.is_(None)).order_by(FlashCard.id)))
        if not chapters or not cards:
            print("Nothing to do: no imported textbook, or no cards without a chapter.")
            return 0
        embed = get_embed_model().get_text_embedding_batch
        search = vector_search(db, embed, f"data_{get_settings().book_table_name}")
        books = books_of(db, subject)
        picked: Counter = Counter()
        for start in range(0, len(cards), BATCH):
            batch = cards[start:start + BATCH]
            items = []
            for card in batch:
                answer = (card.answers or [""])[0]
                hits = search(f"{card.question} {answer}", 3, books)
                rows = db.scalars(select(BookSection).where(BookSection.id.in_(hits)))
                items.append({"id": card.id, "question": card.question, "answer": answer,
                              "nearby_sections": [f"{r.chapter_title} › {r.title}" for r in rows]})
            data = chat_json(PROMPT, {
                "chapters": [{"number": n, "title": c["title"]} for n, c in chapters.items()],
                "cards": items,
            })
            answers = {i.get("id"): i.get("chapter") for i in data.get("items") or []}
            for card in batch:
                chapter = chapters.get(answers.get(card.id))
                if chapter is None:
                    picked["(no chapter)"] += 1
                    continue
                picked[f"{chapter['number']}. {chapter['title']}"] += 1
                if args.confirm:
                    card.chapter_book_hash = chapter["book_hash"]
                    card.chapter_no = chapter["number"]
            db.commit()
            print(f"  {start + len(batch)}/{len(cards)}", flush=True)
        for name, count in picked.most_common():
            print(f"{count:>4}  {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
