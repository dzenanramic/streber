from pydantic import BaseModel, Field


class QuestionModel(BaseModel):
    text: str = Field(..., min_length=1, max_length=8000)
    subject: str | None = Field(default=None, max_length=120)
class SourceOut(BaseModel):
    file_name: str | None = None
    file_path: str | None = None
    score: float | None = None
    text: str = ""
    section_id: int | None = None
    chapter: str | None = None
    page: int | None = None
class QuestionOut(BaseModel):
    answer: str
    sources: list[SourceOut] = []


class RetrievedChunk(BaseModel):
    text: str
    file_name: str | None = None
    score: float | None = None
    metadata: dict | None = None
