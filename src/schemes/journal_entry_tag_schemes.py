from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class JournalEntryTagBase(BaseModel):
    tag_name: str


class JournalEntryTagCreate(JournalEntryTagBase):
    journal_entry_id: int


class JournalEntryTagOut(JournalEntryTagBase):
    id: int

    class Config:
        orm_mode = True


class JournalEntryTagInEntryOut(BaseModel):
    id: int
    tag_name: str

    class Config:
        orm_mode = True