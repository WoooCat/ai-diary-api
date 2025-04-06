from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from src.schemes.journal_entry_schemes import JournalEntryOut


class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str]
    email: Optional[EmailStr]
    password: Optional[str]

class UserOut(UserBase):
    id: int
    items: List[JournalEntryOut] = []

    class Config:
        orm_mode = True
