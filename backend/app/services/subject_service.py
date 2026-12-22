"""Predmeti za kartice.

Izvor istine: jedan podfolder po predmetu u data/flash_cards/
(npr. data/flash_cards/patologija/). Predmet postoji kad ima folder
(ili već ima kartice u bazi). Predmet je "spreman" za vježbanje kad
ima i knjige i generisane kartice — novi predmet bez knjiga vraća
grešku dok se knjige ne dodaju i ne parsiraju (POST /flash-cards/).
"""

import re
from pathlib import Path

from fastapi import HTTPException

VALID = re.compile(r"^[a-z0-9_\-]+$")


def normalize_subject(name: str) -> str:
    """'Patologija' / '  PATOLOGIJA ' -> kanonski naziv foldera."""
    slug = " ".join((name or "").strip().lower().split()).replace(" ", "_")
    slug = re.sub(r"[^a-z0-9_\-]", "", slug)
    return slug


class SubjectService:
    def __init__(self, root: Path):
        self.root = Path(root)

    def folder(self, subject: str) -> Path:
        return self.root / normalize_subject(subject)

    def folder_subjects(self) -> list[str]:
        if not self.root.exists():
            return []
        return sorted(p.name for p in self.root.iterdir() if p.is_dir())

    def books_in(self, subject: str) -> list[Path]:
        folder = self.folder(subject)
        if not folder.exists():
            return []
        return sorted(p for p in folder.iterdir() if p.is_file())

    def status(self, subject: str, db_subjects: set[str] | None = None,
               card_counts: dict[str, int] | None = None,
               textbooks: set[str] | None = None) -> dict:
        """Jedno mjesto koje kaže da li predmet postoji i je li spreman."""
        name = normalize_subject(subject)
        db_subjects = db_subjects or set()
        card_counts = card_counts or {}
        folder_exists = self.folder(name).exists()
        exists = folder_exists or name in db_subjects
        books = self.books_in(name)
        cards = card_counts.get(name, 0)
        # An imported textbook counts: it need not be in the subject's folder.
        has_books = bool(books) or name in (textbooks or set())
        ready = has_books and cards > 0
        return {
            "name": name,
            "exists": exists,
            "has_books": has_books,
            "book_count": len(books),
            "card_count": cards,
            "ready": ready,
        }

    def require_subject(self, subject: str, db_subjects: set[str] | None = None,
                        card_counts: dict[str, int] | None = None,
                        require_cards: bool = True,
                        textbooks: set[str] | None = None) -> str:
        """Vrati kanonski naziv ili baci HTTP grešku sa jasnom porukom."""
        st = self.status(subject, db_subjects, card_counts, textbooks)
        name = st["name"]
        if not name:
            raise HTTPException(422, detail="Naziv predmeta ne može biti prazan.")
        if not st["exists"]:
            raise HTTPException(
                404,
                detail=f"Predmet '{name}' ne postoji. Dodaj ga iz dropdowna "
                       f"pored dugmeta Vježbaj, pa ubaci knjige u "
                       f"data/flash_cards/{name}/.",
            )
        if not st["has_books"]:
            raise HTTPException(
                422,
                detail=f"Predmet '{name}' postoji, ali još nema knjiga. "
                       f"Dodaj fajlove u data/flash_cards/{name}/, pa klikni "
                       f"'Kreiraj kartice'.",
            )
        if require_cards and st["card_count"] == 0:
            raise HTTPException(
                422,
                detail=f"Predmet '{name}' ima knjige, ali kartice još nisu "
                       f"generisane. Klikni 'Kreiraj kartice' za predmet "
                       f"'{name}'.",
            )
        return name

    def create_subject(self, name: str) -> dict:
        slug = normalize_subject(name)
        if not slug or not VALID.match(slug):
            raise HTTPException(
                422,
                detail="Naziv predmeta može sadržavati samo slova, brojeve, "
                       "razmak, '-' i '_'.",
            )
        folder = self.folder(slug)
        if folder.exists():
            raise HTTPException(409, detail=f"Predmet '{slug}' već postoji.")
        folder.mkdir(parents=True, exist_ok=True)
        return {"name": slug, "path": str(folder)}
