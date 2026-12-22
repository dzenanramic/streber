"""Book section -> testable facts -> checked, translated, de-duplicated cards.

Every stage is saved, so a section is never paid for twice and a failed run
resumes where it stopped.
"""

import math
import re
from collections.abc import Callable, Iterator
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from ..clients.llm import LLMError, chat_json
from ..logging_config import get_logger
from ..models import BookSection, CardFact, FlashCard
from ..repository.flash_cards_repository import FlashCardsRepository
from ..schemas.flash_cards_schema import FlashCardIn
from . import card_prompts as prompts
from .book_import import normalize

logger = get_logger(__name__)

LLM = Callable[..., dict]
Embed = Callable[[list[str]], list[list[float]]]

BATCH = 8
DUPLICATE_SIMILARITY = 0.9
MIN_QUOTE = 25
EXAM_HINTS = 8


def cosine(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b, strict=True))
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return dot / norm if norm else 0.0


def quote_in(quote: str, text: str) -> bool:
    wanted = normalize(quote)
    return len(wanted) >= MIN_QUOTE and wanted in normalize(text)


def page_of(section: BookSection, quote: str) -> int:
    head = normalize(quote)[:50]
    offsets = section.page_offsets
    for i, (start, page) in enumerate(offsets):
        end = offsets[i + 1][0] + 60 if i + 1 < len(offsets) else len(section.text)
        if head in normalize(section.text[start:end]):
            return page
    return section.page_start


def symbols_kept(source: str, translated: str) -> bool:
    """A translation must not lose a number or flip a comparison."""
    def signature(text: str):
        numbers = [n.replace(",", ".") for n in re.findall(r"\d+(?:[.,]\d+)?", text)]
        return set(numbers), {s for s in "≤≥" if s in text}

    numbers, signs = signature(source)
    got_numbers, got_signs = signature(translated)
    return numbers <= got_numbers and signs <= got_signs


class CardGenerator:
    def __init__(self, db: Session, embed: Embed, llm: LLM = chat_json, translator: str = "deepseek"):
        self.db = db
        self.embed = embed
        self.llm = llm
        self.translator = translator
        self.repo = FlashCardsRepository(db)
        self._existing: list[list[float]] = []
        self._exam: list[tuple[str, list[float]]] = []
        self._loaded = False

    # -- existing cards ------------------------------------------------------

    def _load_cards(self, subject: str):
        """Embeddings of every card in the subject (computed once, then stored)."""
        if self._loaded:
            return
        cards = list(self.db.scalars(select(FlashCard).where(FlashCard.subject == subject)).all())
        missing = [c for c in cards if not c.embedding]
        if missing:
            vectors = self.embed([self._card_text(c.question, (c.answers or [""])[0]) for c in missing])
            for card, vector in zip(missing, vectors, strict=True):
                card.embedding = vector
            self.db.commit()
        self._existing = [c.embedding for c in cards if c.embedding and c.status != "deleted"]
        self._exam = [(c.question, c.embedding) for c in cards if c.section_id is None and c.embedding]
        self._loaded = True

    @staticmethod
    def _card_text(question: str, answer: str) -> str:
        return f"{question}\n{answer}"

    def _exam_hints(self, section: BookSection) -> list[str]:
        if not self._exam:
            return []
        [vector] = self.embed([f"{section.title}\n{section.text[:2000]}"])
        ranked = sorted(self._exam, key=lambda item: cosine(vector, item[1]), reverse=True)
        return [question for question, _ in ranked[:EXAM_HINTS]]

    # -- stages --------------------------------------------------------------

    def extract_facts(self, section: BookSection, subject: str) -> list[CardFact]:
        data = self.llm(prompts.FACTS, {
            "subject": subject, "title": section.title, "text": section.text,
            "past_exam_questions": self._exam_hints(section),
        })
        facts = []
        for item in data.get("facts") or []:
            fact = str(item.get("fact") or "").strip()
            quote = str(item.get("quote") or "").strip()
            if not fact or not quote_in(quote, section.text):
                logger.info("Fact dropped, quote not in book: %r", quote[:80])
                continue
            try:
                importance = min(3, max(1, int(item.get("importance", 2))))
            except (TypeError, ValueError):
                importance = 2
            facts.append(CardFact(section_id=section.id, fact_en=fact, quote_en=quote,
                                  importance=importance, page=page_of(section, quote)))
        self.db.add_all(facts)
        section.facts_extracted_at = datetime.now(UTC)
        self.db.commit()
        return facts

    def _drop(self, fact: CardFact, reason: str):
        fact.status, fact.drop_reason = "dropped", reason[:300]

    def write_cards(self, subject: str, facts: list[CardFact]) -> list[int]:
        """Facts -> saved cards. Returns the new card ids."""
        self._load_cards(subject)
        section = self.db.get_one(BookSection, facts[0].section_id)
        by_id = {f.id: f for f in facts}
        data = self.llm(prompts.WRITE, {
            "section": section.title,
            "facts": [{"id": f.id, "fact": f.fact_en, "quote": f.quote_en} for f in facts],
            "past_exam_questions": self._exam_hints(section),
        })
        drafts: dict[int, dict] = {}
        for item in data.get("cards") or []:
            fact = by_id.get(item.get("id"))
            question = str(item.get("question") or "").strip()
            answer = str(item.get("answer") or "").strip()
            if fact and question and answer:
                drafts[fact.id] = {"id": fact.id, "question": question, "answer": answer,
                                   "quote": fact.quote_en}
        for fact in facts:
            if fact.id not in drafts:
                self._drop(fact, "no card written")

        if drafts:
            checked = self.llm(prompts.CHECK, {"cards": list(drafts.values())})
            verdicts = {r.get("id"): r for r in checked.get("results") or []}
            for fact_id in list(drafts):
                verdict = verdicts.get(fact_id) or {}
                if verdict.get("supported") is not True:
                    self._drop(by_id[fact_id], f"check: {verdict.get('reason', 'no verdict')}")
                    del drafts[fact_id]
        if not drafts:
            self.db.commit()
            return []

        translated = self.llm(prompts.TRANSLATE, {
            "glossary": prompts.GLOSSARY,
            "cards": [{"id": d["id"], "question": d["question"], "answer": d["answer"],
                       "passage": d["quote"]} for d in drafts.values()],
        }, provider=self.translator)
        results = {t.get("id"): t for t in translated.get("cards") or []}

        ready = []
        for fact_id, draft in drafts.items():
            item = results.get(fact_id) or {}
            question, answer, passage = (str(item.get(k) or "").strip()
                                         for k in ("question", "answer", "passage"))
            if not (question and answer and passage):
                continue  # stays pending, translated again next time
            if not (symbols_kept(draft["answer"], answer) and symbols_kept(draft["quote"], passage)):
                self._drop(by_id[fact_id], "translation changed a number or ≤/≥")
                continue
            ready.append((fact_id, draft, question, answer, passage))

        ids = []
        if ready:
            vectors = self.embed([self._card_text(q, a) for _, _, q, a, _ in ready])
            for (fact_id, draft, question, answer, passage), vector in zip(ready, vectors, strict=True):
                fact = by_id[fact_id]
                card = None
                if all(cosine(vector, other) < DUPLICATE_SIMILARITY for other in self._existing):
                    card = self.repo.create_flash_card(
                        FlashCardIn(subject=subject, question=question, answers=[answer]),
                        section_id=fact.section_id, page=fact.page, passage=passage,
                        quote_en=fact.quote_en, question_en=draft["question"],
                        answer_en=draft["answer"], importance=fact.importance,
                        translator=self.translator, embedding=vector,
                    )
                if card is None:
                    self._drop(fact, "duplicate of an existing card")
                    continue
                fact.status = "carded"
                self._existing.append(vector)
                ids.append(card.id)
        self.db.commit()
        return ids

    # -- run -----------------------------------------------------------------

    def _pending(self, section_ids: list[int], importance: int, limit: int) -> list[CardFact]:
        """Pending facts of one section (cards are written one section at a time)."""
        for section_id in section_ids:
            facts = list(self.db.scalars(
                select(CardFact)
                .where(CardFact.section_id == section_id, CardFact.status == "pending",
                       CardFact.importance == importance)
                .order_by(CardFact.id).limit(limit)
            ).all())
            if facts:
                return facts
        return []

    def run(self, subject: str, section_ids: list[int], count: int) -> Iterator[dict]:
        """Yield progress events until `count` new cards exist or nothing is left.

        Core facts of every section come first; lesser facts only after all the
        sections have been read.
        """
        stmt = select(BookSection).where(BookSection.id.in_(section_ids)).order_by(BookSection.position)
        sections = list(self.db.scalars(stmt).all())
        ids = [s.id for s in sections]
        created: list[int] = []
        tried: set[int] = set()

        def fill(importance: int):
            while len(created) < count:
                facts = self._pending(ids, importance, min(BATCH, count - len(created) + 3))
                facts = [f for f in facts if f.id not in tried]
                if not facts:
                    return
                tried.update(f.id for f in facts)
                new = self.write_cards(subject, facts)
                created.extend(new)
                if new:
                    yield {"event": "cards", "ids": new, "created": len(created)}

        try:
            yield from fill(3)
            for n, section in enumerate(sections, 1):
                if len(created) >= count:
                    break
                if section.facts_extracted_at is not None:
                    continue
                self._load_cards(subject)
                yield {"event": "progress",
                       "message": f"Čitam: {section.title} ({n}/{len(sections)})"}
                self.extract_facts(section, subject)
                yield from fill(3)
            for importance in (2, 1):
                yield from fill(importance)
        except LLMError as exc:
            self.db.rollback()
            logger.warning("Card generation stopped: %s", exc)
            yield {"event": "error", "message": "Model trenutno nije dostupan. Pokušaj ponovo."}
        yield self.summary(sections, created)

    def summary(self, sections: list[BookSection], created: list[int]) -> dict:
        read = sum(s.facts_extracted_at is not None for s in sections)
        pending = self.db.scalar(
            select(CardFact.id).where(CardFact.section_id.in_([s.id for s in sections]),
                                      CardFact.status == "pending").limit(1)
        )
        return {
            "event": "done", "ids": created, "created": len(created),
            "sections_done": read, "sections_total": len(sections),
            "more": read < len(sections) or pending is not None,
        }
