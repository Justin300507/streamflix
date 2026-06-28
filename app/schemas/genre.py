from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class GenreCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)


class GenreUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1)
    description: Optional[str] = Field(default=None, min_length=1)


class GenreResponse(BaseModel):
    id: int
    title: str
    description: str

    model_config = ConfigDict(from_attributes=True)


class GenreRead(BaseModel):
    id: int
    title: str
    description: str

    model_config = ConfigDict(from_attributes=True)
