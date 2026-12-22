import hashlib
from datetime import UTC, datetime

from pydantic import BaseModel, Field, field_validator


def content_hash_of(subject: str, question: str) -> str:
    """Stabilan hash za dedup (normalizovan whitespace, case-insensitive)."""
    normalized = " ".join((subject or "").strip().lower().split())
    normalized_q = " ".join((question or "").strip().lower().split())
    return hashlib.sha256(f"{normalized}|{normalized_q}".encode()).hexdigest()


class FlashCardIn(BaseModel):
    """Kartica = otvoreno pitanje + AI referentni odgovor (answers[,0] = referentni).

    Loš item se odbija, ne ruši seriju. Višak polja iz starog LLM formata
    (type/options/correct_answers) ignoriše se — model_config to dozvoljava.
    """

    model_config = {"extra": "ignore"}

    subject: str = Field(min_length=1)
    question: str = Field(min_length=1)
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

    @field_validator("answers", mode="before")
    @classmethod
    def _to_str_list(cls, v):
        if v is None:
            return []
        if isinstance(v, str):
            return [v] if v.strip() else []
        if isinstance(v, (list, tuple)):
            return [str(x).strip() for x in v if x is not None and str(x).strip() != ""]
        return [str(v)]

    @property
    def content_hash(self) -> str:
        return content_hash_of(self.subject, self.question)

    @property
    def reference_answer(self) -> str:
        return self.answers[0] if self.answers else ""


class FlashCardPayload(BaseModel):
    """Ugovor sa LLM-om: json_object mod zahtijeva top-level objekat."""

    model_config = {"extra": "ignore"}

    cards: list[FlashCardIn] = Field(default_factory=list)


class FlashCardOut(BaseModel):
    id: int
    subject: str
    question: str
    answers: list[str] | None = None
    reps: int = 0
    lapses: int = 0
    state: int = 0
    due_at: datetime | None = None
    stability: float | None = None
    difficulty: float | None = None
    status: str = "active"
    page: int | None = None
    passage: str | None = None
    # The textbook's own words; "passage" may be their translation.
    quote_en: str | None = None
    source: str | None = None
    report_note: str | None = None

    model_config = {"from_attributes": True, "extra": "ignore"}

    @field_validator("reps", "lapses", "state", mode="before")
    @classmethod
    def _none_to_zero(cls, v):
        return 0 if v is None else v

    @field_validator("due_at")
    @classmethod
    def _utc(cls, v):
        return v.replace(tzinfo=UTC) if v is not None and v.tzinfo is None else v


class EvaluateAnswerIn(BaseModel):
    user_answer: str = Field(min_length=1)

    @field_validator("user_answer", mode="before")
    @classmethod
    def _strip(cls, v):
        return str(v).strip() if v is not None else v


class EvaluateAnswerOut(BaseModel):
    """A grading suggestion. Nothing is scheduled until the review is sent."""

    is_correct: bool
    probability: float
    score: int | None = None
    reference_answer: str
    suggested_rating: int


class ReviewIn(BaseModel):
    rating: int = Field(ge=1, le=4)
    # The answer was looked at before attempting it: that counts as "Again".
    revealed: bool = False
    user_answer: str = Field(default="", max_length=8000)
    probability: float = Field(default=0.0, ge=0, le=1)
    score: int | None = None


class ReviewOut(BaseModel):
    rating: int
    due_at: datetime
    state: int
    reps: int


class ReportIn(BaseModel):
    note: str | None = Field(default=None, max_length=1000)


class FlashCardUpdate(BaseModel):
    subject: str | None = Field(default=None, min_length=1, max_length=120)
    question: str | None = Field(default=None, min_length=1, max_length=5000)
    answers: list[str] | None = Field(default=None, max_length=20)
