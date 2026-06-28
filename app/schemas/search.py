from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class SearchCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    genre: Optional[str] = None
    content: Optional[str] = None


class SearchUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    genre: Optional[str] = None
    content: Optional[str] = None


class SearchResponse(BaseModel):
    id: int
    title: str
    description: str
    genre: Optional[str] = None
    content: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
