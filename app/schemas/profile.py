from typing import Optional
from pydantic import BaseModel, Field, ConfigDict

class ProfileCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    avatar_url: Optional[str] = None

class ProfileUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    avatar_url: Optional[str] = None

class ProfileResponse(BaseModel):
    id: int
    title: str
    description: str
    avatar_url: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class ProfileRead(ProfileResponse):
    """Schema for reading profile data (alias of ProfileResponse)."""
    pass
