import re
from pathlib import Path

import pymupdf4llm
from pydantic import ValidationError
from unstructured.partition.docx import partition_docx

from ..clients.deepseek_client import get_flash_card_response, parse_flash_card_payload
from ..logging_config import get_logger
from ..schemas.flash_cards_schema import FlashCardIn

logger = get_logger(__name__)

CHUNK_CHARS = 4000


def chunk_text(text: str, max_chars: int = CHUNK_CHARS) -> list[str]:
    """Podijeli tekst na chunkove <= max_chars, po granicama paragrafa,
    pa po rečenicama za duge paragrafe. Nikad ne siječe riječ."""
    if not text or not text.strip():
        return []
    chunks: list[str] = []
    current = ""
    for paragraph in re.split(r"\n\s*\n", text):
        paragraph = paragraph.strip()
        if not paragraph:
            continue
        pieces = [paragraph]
        if len(paragraph) > max_chars:
            pieces = [
                s.strip() for s in re.split(r"(?<=[.!?])\s+", paragraph) if s.strip()
            ] or [paragraph]
        for piece in pieces:
            while len(piece) > max_chars:
                cut = piece.rfind(" ", 0, max_chars)
                if cut <= 0:
                    cut = max_chars
                if current:
                    chunks.append(current)
                    current = ""
                chunks.append(piece[:cut].strip())
                piece = piece[cut:].strip()
            candidate = f"{current}\n\n{piece}" if current else piece
            if len(candidate) <= max_chars:
                current = candidate
            else:
                if current:
                    chunks.append(current)
                current = piece
    if current:
        chunks.append(current)
    return chunks


class FlashCardService:
    """Generiše kartice iz fajlova. Bez vektorskog pretraživanja —
    kartice se izvode direktno iz teksta pitanja (RAG nije potreban
    i bio je mrtav kod)."""

    def parse_flash_card_questions(self, flash_card_questions: Path) -> str:
        """Vrati sirovi tekst fajla. Baci ValueError za nepodržane
        formate (npr. stari binarni .doc) — router to hvata po fajlu."""
        path = Path(flash_card_questions)
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            text = pymupdf4llm.to_markdown(str(path))
            logger.debug("Parsed PDF %s (%d chars)", path, len(text or ""))
            return text or ""
        if suffix == ".docx":
            elements = partition_docx(filename=str(path))
            return "\n\n".join(str(element) for element in elements)
        if suffix == ".doc":
            raise ValueError(
                f"{path.name}: .doc (stari binarni format) nije podržan — "
                "sačuvaj kao .docx"
            )
        raise ValueError(f"{path.name}: nepodržan format '{suffix}'")

    def get_flash_card_answers(self, text: str) -> list:
        """Tekst → validirane FlashCardIn kartice. Loš chunk ili loš
        item se preskače s upozorenjem, ne ruši cijelu seriju."""
        cards = []
        for chunk in chunk_text(text):
            try:
                raw = get_flash_card_response(chunk)
                items = parse_flash_card_payload(raw)["cards"]
            except ValueError as exc:
                logger.warning("Preskačem chunk (%s)", exc)
                continue
            for item in items:
                try:
                    cards.append(FlashCardIn.model_validate(item))
                except ValidationError as exc:
                    # Jedna loša kartica nikad ne ruši ostale.
                    logger.warning("Preskačem nevalidnu karticu %r (%s)", item, exc)
        return cards
