from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class LanguageCode(str, Enum):
    hi = "hi"
    kn = "kn"
    bn = "bn"
    or_ = "or"
    ta = "ta"
    te = "te"
    en = "en"


class QueryRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Worker's question in their language")
    language: LanguageCode
    location: str | None = Field(None, description="Optional location to personalize guidance")


class SourceMetadata(BaseModel):
    title: str
    source_url: str
    circular_number: str | None = None
    department: str | None = None
    date_published: datetime | None = None


class Citation(BaseModel):
    snippet: str
    metadata: SourceMetadata


class QueryResponse(BaseModel):
    answer: str
    language: LanguageCode
    citations: list[Citation]
    next_steps: list[str]
    escalation_required: bool = False
    contact: str | None = None
