from pathlib import Path

from fastapi import Depends, Query

from ..config import Settings, get_settings
from ..database import get_db
from ..repository.flash_cards_repository import FlashCardsRepository
from ..services.book_service import BookService
from ..services.flash_card_service import FlashCardService
from ..services.subject_service import SubjectService
from .embed_dependencies import get_embed_model

ROOT_ROUTE = Path(__file__).resolve().parents[2]
FLASH_CARDS_ROOT = ROOT_ROUTE / "data/flash_cards"


def get_subject_service() -> SubjectService:
    return SubjectService(FLASH_CARDS_ROOT)


def get_flash_card_services(
    subject: str = Query(..., min_length=1, description="Naziv predmeta"),
    settings: Settings = Depends(get_settings),
    embed_model=Depends(get_embed_model),
    db=Depends(get_db),
):
    """Knjige se čitaju samo iz foldera traženog predmeta.

    Nepostojeći predmet -> 404, postojeći bez knjiga -> 422
    (vidi SubjectService.require_subject).
    """
    subject_service = get_subject_service()
    repo = FlashCardsRepository(db=db)
    counts = repo.subject_counts()
    # POST (kreiranje) ne traži postojeće kartice — on ih tek pravi.
    name = subject_service.require_subject(
        subject, db_subjects=set(counts), card_counts=counts, require_cards=False
    )
    book_service = BookService(
        route=subject_service.folder(name), settings=settings, embed_model=embed_model
    )
    flash_card_service = FlashCardService()

    return book_service, flash_card_service
