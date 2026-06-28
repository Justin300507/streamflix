from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class WatchlistCreate(BaseModel):
    title: str = Field(min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)
    content_id: int = Field(..., ge=1)
    profile_id: int = Field(..., ge=1)

    model_config = ConfigDict(from_attributes=True)


class WatchlistUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)
    order: Optional[int] = Field(default=None, ge=0)

    model_config = ConfigDict(from_attributes=True)


class WatchlistResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    content_id: int
    profile_id: int
    order: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)
