import json
from pathlib import Path

from fastapi import APIRouter, Body, Depends, Query
from fastapi.responses import StreamingResponse

from ..database import get_db
from ..dependencies.flash_card_dependencies import (
    get_flash_card_services,
    get_subject_service,
)
from ..logging_config import get_logger
from ..repository.flash_cards_repository import FlashCardsRepository
from ..services.book_service import BookService
from ..services.flash_card_service import FlashCardService
from ..services.subject_service import SubjectService

logger = get_logger(__name__)

router = APIRouter(prefix="/flash-cards", tags=["flash-cards"])


def _all_subjects(subject_service: SubjectService, repo: FlashCardsRepository) -> list[dict]:
    counts = repo.subject_counts()
    names = sorted(set(subject_service.folder_subjects()) | set(counts))
    return [
        subject_service.status(name, db_subjects=set(counts), card_counts=counts)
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
    summary = None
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


@router.get("/")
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
        subject, db_subjects=set(counts), card_counts=counts
    )
    return flash_card_repository.list_flash_cards(
        subject=name, limit=limit, offset=offset, shuffle=shuffle
    )
