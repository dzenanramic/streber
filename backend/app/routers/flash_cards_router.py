import json
from pathlib import Path

from fastapi import APIRouter, Body, Depends, File, HTTPException, Query, UploadFile
from fastapi.responses import StreamingResponse

from ..clients.jev_client import JevClient, JevError, get_jev_client
from ..config import get_settings
from ..database import get_db
from ..dependencies.flash_card_dependencies import (
    get_flash_card_services,
    get_subject_service,
)
from ..logging_config import get_logger
from ..repository.flash_cards_repository import FlashCardsRepository
from ..schemas.flash_cards_schema import (
    EvaluateAnswerIn,
    EvaluateAnswerOut,
    FlashCardOut,
    FlashCardUpdate,
    ReportIn,
    ReviewIn,
    ReviewOut,
)
from ..services.book_service import BookService, UploadRejected, save_uploaded_book
from ..services.flash_card_service import FlashCardService
from ..services.fsrs_service import rating_from
from ..services.subject_service import SubjectService, normalize_subject

logger = get_logger(__name__)

router = APIRouter(prefix="/flash-cards", tags=["flash-cards"])


def _all_subjects(subject_service: SubjectService, repo: FlashCardsRepository) -> list[dict]:
    counts = repo.subject_counts()
    textbooks = repo.textbook_subjects()
    names = sorted(set(subject_service.folder_subjects()) | set(counts))
    return [
        subject_service.status(name, db_subjects=set(counts), card_counts=counts,
                               textbooks=textbooks)
        for name in names
    ]


@router.get("/subjects")
def list_subjects(
    subject_service: SubjectService = Depends(get_subject_service),
    db=Depends(get_db),
):
    """Svi predmeti: folderi u data/flash_cards/ + oni sa karticama u bazi.

    ready=True znači da ima i knjiga i kartica — samo takvi se mogu vježbati.
    """
    return _all_subjects(subject_service, FlashCardsRepository(db=db))


@router.post("/subjects", status_code=201)
def create_subject(
    payload: dict = Body(...),
    subject_service: SubjectService = Depends(get_subject_service),
):
    """Dodaj novi predmet (prazan folder). Kartice tek kad se dodaju
    knjige i klikne 'Kreiraj kartice'."""
    name = (payload or {}).get("name") or (payload or {}).get("subject") or ""
    return subject_service.create_subject(name)


def _subject_folder(subject_service, subject):
    name = normalize_subject(subject)
    if not name or not subject_service.folder(name).exists():
        raise HTTPException(404, detail=f"Predmet '{name}' ne postoji. Prvo ga dodaj.")
    return name, subject_service.folder(name)


@router.get("/subjects/{subject}/files")
def list_subject_files(subject: str, subject_service: SubjectService = Depends(get_subject_service)):
    name, folder = _subject_folder(subject_service, subject)
    return {"subject": name, "files": [
        {"file_name": f.name, "file_path": str(f), "suffix": f.suffix, "size_bytes": f.stat().st_size}
        for f in sorted(folder.iterdir()) if f.is_file()]}


@router.post("/subjects/{subject}/files", status_code=201)
async def upload_subject_files(subject: str, files: list[UploadFile] = File(...),
                               subject_service: SubjectService = Depends(get_subject_service),
                               settings=Depends(get_settings), db=Depends(get_db)):
    name, folder = _subject_folder(subject_service, subject)
    limit = getattr(settings, "max_upload_bytes", None) or settings.max_book_bytes
    allowed = tuple(e.lower() for e in settings.allowed_book_extensions) if getattr(settings, "allowed_book_extensions", None) else (".pdf", ".docx")
    results = []
    for upload in files:
        try:
            results.append(await save_uploaded_book(upload, folder, limit, allowed=allowed, db=db, subject=name))
        except UploadRejected as e:
            raise HTTPException(e.status_code, e.detail) from e
    return {"subject": name, "uploaded": results, "count": len(results)}


@router.delete("/subjects/{subject}/files/{filename}")
def delete_subject_file(subject: str, filename: str, subject_service: SubjectService = Depends(get_subject_service)):
    name, folder = _subject_folder(subject_service, subject)
    cand = (folder / Path(filename).name).resolve()
    if cand.parent != folder.resolve() or not cand.is_file():
        raise HTTPException(404, detail="Fajl nije pronađen.")
    cand.unlink()
    return {"deleted": cand.name, "subject": name}


def iter_create_flash_cards(book_service, flash_card_service, repo):
    """Generator napretka: po jedan dict po fajlu + završni summary.

    Isto što POST radi, ali javlja svaki korak da frontend može
    prikazati progress (fajl i/od ukupno, generisane kartice).
    """
    question_files = book_service.list_books()
    total = len(question_files)
    created = skipped_duplicates = 0
    errors = []

    yield {"event": "start", "total_files": total, "files": [q.name for q in question_files]}

    for i, q in enumerate(question_files, 1):
        yield {"event": "file", "index": i, "total": total, "file": q.name, "stage": "parsiranje"}
        try:
            text = flash_card_service.parse_flash_card_questions(q)
        except ValueError as exc:
            logger.warning("Preskačem fajl: %s", exc)
            errors.append(str(exc))
            yield {"event": "file_done", "index": i, "total": total, "file": q.name,
                   "status": "error", "error": str(exc),
                   "created": created, "skipped_duplicates": skipped_duplicates}
            continue

        try:
            cards = flash_card_service.get_flash_card_answers(text)
        except Exception as exc:
            logger.exception("Greška pri generisanju kartica iz %s", q)
            errors.append(f"{q.name}: {exc}")
            yield {"event": "file_done", "index": i, "total": total, "file": q.name,
                   "status": "error", "error": f"{q.name}: {exc}",
                   "created": created, "skipped_duplicates": skipped_duplicates}
            continue

        file_created = file_skipped = 0
        for card in cards:
            # Subjekt je folder iz kojeg je fajl došao, ne LLM-ova procjena —
            # inače kartice završe rasute pod pogrešnim predmetima
            # (npr. pedijatrija iz farmakologija fajlova).
            card.subject = Path(book_service.route).name
            if repo.create_flash_card(card) is None:
                skipped_duplicates += 1
                file_skipped += 1
            else:
                created += 1
                file_created += 1
                logger.info("Creating flash card: %s", card.subject)

        yield {"event": "file_done", "index": i, "total": total, "file": q.name,
               "status": "done", "cards": len(cards),
               "file_created": file_created, "file_skipped": file_skipped,
               "created": created, "skipped_duplicates": skipped_duplicates}

    yield {
        "event": "done",
        "created": created,
        "skipped_duplicates": skipped_duplicates,
        "errors": errors,
        "total_files": total,
        "status": "success" if not errors else "partial",
        "message": (
            f"Kreirano {created} kartica iz {total} fajlova, preskočeno "
            f"duplikata {skipped_duplicates}, fajlova sa greškom {len(errors)}"
        ),
    }


@router.post("/")
def create_flash_cards(
    service: tuple[BookService, FlashCardService] = Depends(get_flash_card_services),
    db=Depends(get_db),
):
    flash_card_repository = FlashCardsRepository(db=db)
    book_service, flash_card_service = service
    summary: dict = {}
    for event in iter_create_flash_cards(book_service, flash_card_service, flash_card_repository):
        if event["event"] == "done":
            summary = event
    return {
        "Card questions status": summary["message"],
        "created": summary["created"],
        "skipped_duplicates": summary["skipped_duplicates"],
        "errors": summary["errors"],
    }


@router.post("/stream")
def create_flash_cards_stream(
    service: tuple[BookService, FlashCardService] = Depends(get_flash_card_services),
    db=Depends(get_db),
):
    """Ista stvar kao POST /, ali kao SSE stream — frontend prikazuje
    progress fajl po fajl i potvrdu na kraju."""
    flash_card_repository = FlashCardsRepository(db=db)
    book_service, flash_card_service = service

    def gen():
        for event in iter_create_flash_cards(book_service, flash_card_service, flash_card_repository):
            yield f"data: {json.dumps(event, ensure_ascii=False)}\n\n"

    return StreamingResponse(
        gen(), media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


@router.get("/", response_model=list[FlashCardOut])
def get_cards(
    subject: str = Query(..., min_length=1, description="Naziv predmeta"),
    limit: int = Query(10, ge=1, le=100),
    offset: int = Query(0, ge=0),
    shuffle: bool = Query(True, description="Nasumičan redoslijed kartica"),
    subject_service: SubjectService = Depends(get_subject_service),
    db=Depends(get_db),
):
    """Vježbanje: predmet mora postojati, imati knjige i kartice —
    u suprotnom jasna greška (404/422), ne prazna lista."""
    flash_card_repository = FlashCardsRepository(db=db)
    counts = flash_card_repository.subject_counts()
    name = subject_service.require_subject(
        subject, db_subjects=set(counts), card_counts=counts,
        textbooks=flash_card_repository.textbook_subjects()
    )
    return flash_card_repository.list_flash_cards(
        subject=name, limit=limit, offset=offset, shuffle=shuffle
    )


@router.get("/due", response_model=list[FlashCardOut])
def due_cards(subject: str | None = Query(None), limit: int = Query(20, ge=1, le=200),
              db=Depends(get_db)):
    return FlashCardsRepository(db=db).due_flash_cards(subject=subject, limit=limit)


@router.get("/session", response_model=list[FlashCardOut])
def practice_session(subject: str = Query(..., min_length=1), limit: int = Query(20, ge=1, le=100),
                     settings=Depends(get_settings), db=Depends(get_db)):
    """Daily practice: due cards first, then today's new ones. No repeats."""
    return FlashCardsRepository(db=db).session(
        normalize_subject(subject), limit, settings.new_cards_per_day, settings.timezone
    )


@router.get("/chapter", response_model=list[FlashCardOut])
def chapter_cards(section_id: int = Query(...), limit: int = Query(20, ge=1, le=100),
                  db=Depends(get_db)):
    """Practice for one textbook chapter, named by any of its sections."""
    return FlashCardsRepository(db=db).chapter_cards(section_id, limit)


@router.get("/by-ids", response_model=list[FlashCardOut])
def cards_by_ids(ids: list[int] = Query(..., max_length=100), db=Depends(get_db)):
    return FlashCardsRepository(db=db).cards_by_ids(ids)


@router.get("/hidden", response_model=list[FlashCardOut])
def hidden_cards(subject: str = Query(..., min_length=1), db=Depends(get_db)):
    """Removed, reported and paused cards: everything practice leaves out."""
    return FlashCardsRepository(db=db).hidden_cards(normalize_subject(subject))


@router.get("/stats")
def card_stats(subject: str | None = Query(None), settings=Depends(get_settings), db=Depends(get_db)):
    return FlashCardsRepository(db=db).stats(subject, settings.new_cards_per_day, settings.timezone)


@router.put("/{card_id}", response_model=FlashCardOut)
def update_card(card_id:int, payload:FlashCardUpdate, db=Depends(get_db)):
    repo=FlashCardsRepository(db=db); card=repo.get_flash_card(card_id)
    if card is None: raise HTTPException(404,"Kartica nije pronađena")
    return repo.update_flash_card(card, subject=payload.subject, question=payload.question, answers=payload.answers)
@router.delete("/{card_id}", status_code=204)
def delete_card(card_id:int, db=Depends(get_db)):
    repo=FlashCardsRepository(db=db); card=repo.get_flash_card(card_id)
    if card is None: raise HTTPException(404,"Kartica nije pronađena")
    repo.delete_flash_card(card)
def _card_or_404(repo: FlashCardsRepository, card_id: int):
    card = repo.get_flash_card(card_id)
    if card is None:
        raise HTTPException(status_code=404, detail="Kartica nije pronađena")
    return card


@router.post("/{card_id}/evaluate", response_model=EvaluateAnswerOut)
async def evaluate_answer(
    card_id: int,
    payload: EvaluateAnswerIn,
    jev: JevClient = Depends(get_jev_client),
    db=Depends(get_db),
):
    """Ocijeni odgovor (Jev) i predloži ocjenu. Ništa se ne zakazuje."""
    card = _card_or_404(FlashCardsRepository(db=db), card_id)
    reference = card.answers[0] if card.answers else ""
    try:
        result = await jev.evaluate_answer(card.question, reference, payload.user_answer)
    except JevError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    probability = result["probability"]
    score = result.get("score")
    return EvaluateAnswerOut(
        is_correct=probability >= 0.5, probability=probability, score=score,
        reference_answer=reference, suggested_rating=rating_from(probability, score),
    )


@router.post("/{card_id}/review", response_model=ReviewOut)
def review_card(card_id: int, payload: ReviewIn, settings=Depends(get_settings), db=Depends(get_db)):
    repo = FlashCardsRepository(db=db)
    card = _card_or_404(repo, card_id)
    rating = 1 if payload.revealed else payload.rating
    progress = repo.review(
        card, rating, settings.fsrs_desired_retention, user_answer=payload.user_answer,
        probability=payload.probability, score=payload.score,
    )
    assert progress.due_at is not None  # set by the scheduler
    return ReviewOut(rating=rating, due_at=progress.due_at, state=progress.state, reps=progress.reps)


@router.post("/{card_id}/restore", status_code=204)
def restore_card(card_id: int, db=Depends(get_db)):
    repo = FlashCardsRepository(db=db)
    repo.restore(_card_or_404(repo, card_id))


@router.post("/{card_id}/report", status_code=204)
def report_card(card_id: int, payload: ReportIn, db=Depends(get_db)):
    """Hide a card the student does not trust until someone checks it."""
    repo = FlashCardsRepository(db=db)
    repo.report(_card_or_404(repo, card_id), payload.note)
