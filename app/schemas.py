from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class Document(BaseModel):
    text_chunk: str = Field(min_length=1)
    query: str = Field(min_length=1)


class Query(BaseModel):
    id: int
    relevant_sentence: Optional[str]
    verification: str
    similarity_score: float


class LogResponse(BaseModel):
    id: int
    text_chunk: str
    query: str
    relevant_sentence: Optional[str]
    verification: str
    similarity_score: float
    created_at: Optional[datetime]

    model_config = {"from_attributes": True}