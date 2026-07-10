from pydantic import BaseModel, Field
from typing import Optional
from app.schemas.section import SectionDetailResponse
from app.schemas.user import UserResponse
from app.schemas.invite import InviteResponse

class BoardBase(BaseModel):
    name: str
    description: Optional[str] = None

class BoardCreate(BoardBase):
    pass

class BoardUpdate(BoardBase):
    name: Optional[str] = None

class BoardResponse(BoardBase):
    id: int
    owner_id: int

    model_config = {"from_attributes": True}

class BoardDetailResponse(BoardResponse):
    sections: list[SectionDetailResponse] = Field(default_factory=list)
    members: list[UserResponse] = Field(default_factory=list)
    invites: list[InviteResponse] = Field(default_factory=list)
