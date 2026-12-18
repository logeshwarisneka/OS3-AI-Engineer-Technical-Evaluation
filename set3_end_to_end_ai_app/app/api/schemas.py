
from typing import Optional

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Question about uploaded documents"
    )


class SourceResponse(BaseModel):
    source: str
    page: Optional[int] = None


class ChatResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceResponse]


class UploadResponse(BaseModel):
    filename: str
    message: str
    chunks_created: int


class HealthResponse(BaseModel):
    status: str
    application: str
