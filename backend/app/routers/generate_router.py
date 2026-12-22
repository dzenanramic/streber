"""Cards on request, from the imported textbook."""

import json
import threading

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from ..clients.llm import LLMError
from ..config import get_settings
from ..database import get_db
from ..dependencies.embed_dependencies import get_embed_model
from ..dependencies.flash_card_dependencies import get_subject_service
from ..repository.flash_cards_repository import FlashCardsRepository
from ..services.card_generation import CardGenerator
from ..services.quiz_service import build_quiz
from ..services.subject_service import normalize_subject
from ..services.topic_service import chapter_list, plan_topic, subject_of, vector_search

router = APIRouter(prefix="/generate", tags=["generate"])

# Two runs over the same section would pay twice and make duplicates.
_running = threading.Lock()


class TopicIn(BaseModel):
    request: str = Field(min_length=1, max_length=500)
    may_ask: bool = True
    subject: str = Field(min_length=1, max_length=120)


class CardsIn(BaseModel):
    section_ids: list[int] = Field(min_length=1, max_length=200)
    count: int = Field(default=15, ge=1, le=30)


def get_embed():
    model = get_embed_model()
    return model.get_text_embedding_batch


def get_search(db=Depends(get_db), embed=Depends(get_embed), settings=Depends(get_settings)):
    return vector_search(db, embed, f"data_{settings.book_table_name}")


def get_generator(db=Depends(get_db), embed=Depends(get_embed), settings=Depends(get_settings)):
    return CardGenerator(db, embed, translator=settings.translator)


@router.get("/chapters")
def list_chapters(subject: str = Query(..., min_length=1), db=Depends(get_db)):
    counts = FlashCardsRepository(db).chapter_counts()
    return [{"number": c["number"], "title": c["title_bs"], "book": c["book"],
             "section_ids": c["section_ids"],
             "cards": counts.get((c["book_hash"], c["number"]), 0)}
            for c in chapter_list(db, normalize_subject(subject))]


@router.post("/topic")
def topic(payload: TopicIn, db=Depends(get_db), search=Depends(get_search)):
    try:
        return plan_topic(db, payload.request, search, normalize_subject(payload.subject),
                          may_ask=payload.may_ask)
    except LLMError as exc:
        raise HTTPException(502, detail="Model trenutno nije dostupan.") from exc


class QuizIn(BaseModel):
    request: str = Field(min_length=1, max_length=500)
    subject: str = Field(min_length=1, max_length=120)


@router.post("/quiz")
def quiz(payload: QuizIn, db=Depends(get_db), subjects=Depends(get_subject_service)):
    """A quiz from existing cards, e.g. "10 pitanja iz patologije i 2 iz farmakologije"."""
    names = sorted(set(subjects.folder_subjects()) | set(FlashCardsRepository(db).subject_counts()))
    try:
        return build_quiz(db, payload.request, names, normalize_subject(payload.subject))
    except LLMError as exc:
        raise HTTPException(502, detail="Model trenutno nije dostupan.") from exc


@router.post("/cards")
def cards(payload: CardsIn, generator: CardGenerator = Depends(get_generator),
          db=Depends(get_db)):
    """Server-sent events: progress, cards (as they are ready), done."""
    # Cards are filed under the subject of the textbook they come from.
    subject = subject_of(db, payload.section_ids)
    if subject is None:
        raise HTTPException(422, detail="Sekcije moraju biti iz udžbenika jednog predmeta.")

    def stream():
        # Taken inside the generator so it is always released with it.
        if not _running.acquire(blocking=False):
            busy = {"event": "error", "message": "Kartice se već prave. Sačekaj da završi."}
            yield f"data: {json.dumps(busy, ensure_ascii=False)}\n\n"
            return
        try:
            for event in generator.run(subject, payload.section_ids, payload.count):
                yield f"data: {json.dumps(event, ensure_ascii=False)}\n\n"
        finally:
            _running.release()

    return StreamingResponse(stream(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})
