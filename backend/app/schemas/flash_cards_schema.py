import hashlib
import re
from typing import Literal

from pydantic import BaseModel, Field, field_validator

CardType = Literal[
    "jedan_tacan", "vise_tacnih", "tacno_netacno", "dopuna", "otvoreno"
]

_TYPE_ALIASES = {
    "jedan_tacan": "jedan_tacan",
    "1": "jedan_tacan",
    "jedan tacan": "jedan_tacan",
    "vise_tacnih": "vise_tacnih",
    "vise tacnih": "vise_tacnih",
    "tacno_netacno": "tacno_netacno",
    "tacno/netacno": "tacno_netacno",
    "dopuna": "dopuna",
    "otvoreno": "otvoreno",
}


def content_hash_of(subject: str, question: str) -> str:
    """Stabilan hash za dedup (normalizovan whitespace, case-insensitive)."""
    normalized = " ".join((subject or "").strip().lower().split())
    normalized_q = " ".join((question or "").strip().lower().split())
    return hashlib.sha256(f"{normalized}|{normalized_q}".encode()).hexdigest()


class FlashCardIn(BaseModel):
    """Validacija jedne kartice koju vrati LLM. Loš item se odbija, ne ruši seriju."""

    subject: str = Field(min_length=1)
    question: str = Field(min_length=1)
    type: CardType = "otvoreno"
    options: list[str] = Field(default_factory=list)
    correct_answers: int | None = None
    answers: list[str] = Field(default_factory=list)

    @field_validator("subject", "question", mode="before")
    @classmethod
    def _strip(cls, v):
        return str(v).strip() if v is not None else v

    @field_validator("subject")
    @classmethod
    def _normalize_subject(cls, v):
        """Kanonski oblik kao folder: malo slovo, razmak -> '_'."""
        return " ".join(v.lower().split()).replace(" ", "_")

    @field_validator("type", mode="before")
    @classmethod
    def _normalize_type(cls, v):
        if v is None:
            return "otvoreno"
        key = str(v).strip().lower()
        return _TYPE_ALIASES.get(key, "otvoreno")

    @field_validator("options", "answers", mode="before")
    @classmethod
    def _to_str_list(cls, v):
        if v is None:
            return []
        if isinstance(v, str):
            return [v] if v.strip() else []
        if isinstance(v, (list, tuple)):
            return [str(x).strip() for x in v if x is not None and str(x).strip() != ""]
        return [str(v)]

    @field_validator("correct_answers", mode="before")
    @classmethod
    def _extract_count(cls, v):
        if v is None or v == "":
            return None
        if isinstance(v, bool):
            return None
        if isinstance(v, int):
            return v
        m = re.search(r"\d+", str(v))
        return int(m.group()) if m else None

    @property
    def content_hash(self) -> str:
        return content_hash_of(self.subject, self.question)


class FlashCardPayload(BaseModel):
    """Ugovor sa LLM-om: json_object mod zahtijeva top-level objekat."""

    cards: list[FlashCardIn] = Field(default_factory=list)


class FlashCardOut(BaseModel):
    id: int
    subject: str
    question: str
    type: str | None = None
    options: list[str] | None = None
    correct_answers: int | None = None
    answers: list[str] | None = None

    model_config = {"from_attributes": True}
