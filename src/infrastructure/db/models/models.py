from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import backref, relationship

from config import CATEGORY_TABLE, DISCOUNT_TABLE, PRODUCT_TABLE, RESERVATION_TABLE, SALE_TABLE
from src.infrastructure.db.database import Base


class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    items = relationship(
        'JournalEntry',
        back_populates='user',
        lazy="selectin",
        cascade="all, delete-orphan",
        passive_deletes=True
    )



class JournalEntry(Base):
    __tablename__ = "journal_entries"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.now())
    user_id = Column(Integer, ForeignKey("user.id", ondelete="CASCADE"))
    user = relationship(
        'User',
        back_populates='items',
        lazy="selectin"
    )
    tags = relationship(
        "JournalEntryTag",
        back_populates="journal_entry",
        cascade="all, delete-orphan",
        lazy="selectin",
        passive_deletes=True
    )

class JournalEntryTag(Base):
    __tablename__ = "journal_entry_tags"

    id = Column(Integer, primary_key=True, index=True)
    tag_name = Column(String, nullable=False)
    journal_entry_id = Column(
        Integer,
        ForeignKey("journal_entries.id", ondelete="CASCADE"),
        nullable=False
    )
    journal_entry = relationship(
        "JournalEntry",
        back_populates="tags",
        lazy = "selectin"
    )