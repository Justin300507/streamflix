from datetime import date
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class ContentCreate(BaseModel):
    title: str = Field(min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)
    genre: Optional[str] = None
    url: Optional[str] = None
    duration_seconds: Optional[int] = None
    popularity: Optional[float] = None
    release_date: Optional[date] = None

    model_config = ConfigDict(from_attributes=True)


class ContentUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)
    genre: Optional[str] = None
    url: Optional[str] = None
    duration_seconds: Optional[int] = None
    popularity: Optional[float] = None
    release_date: Optional[date] = None

    model_config = ConfigDict(from_attributes=True)


class ContentResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    genre: Optional[str] = None
    url: Optional[str] = None
    duration_seconds: Optional[int] = None
    popularity: Optional[float] = None
    release_date: Optional[date] = None
    created_at: Optional[date] = None
    updated_at: Optional[date] = None

    model_config = ConfigDict(from_attributes=True)


# Alias used elsewhere in the project
class ContentOut(ContentResponse):
    pass