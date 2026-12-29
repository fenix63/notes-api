from pydantic import BaseModel, Field
from datetime import datetime


class NoteBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    content: str = ""


class NoteCreate(NoteBase):
    pass


class NoteUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=200)
    content: str | None = None


class NoteResponse(NoteBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True   # бывш. orm_mode