# schemas.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

from src.schemes.journal_entry_tag_schemes import JournalEntryTagInEntryOut


class JournalEntryBase(BaseModel):
    content: str

class JournalEntryCreate(JournalEntryBase):
    pass


class JournalEntryOut(JournalEntryBase):
    id: int
    created_at: datetime
    tags: List[JournalEntryTagInEntryOut] = []

    class Config:
        orm_mode = True
