from typing import Optional, Sequence
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from src.infrastructure.db.models.models import JournalEntry
from src.repositories.abstract.abstract_journal_entry_repository import AbstractJournalEntryRepository


class JournalEntryRepository(AbstractJournalEntryRepository):
    """Concrete implementation of JournalEntry repository using SQLAlchemy Database. """

    def __init__(self, db: AsyncSession):
        self.db = db

    # async def get_all_journal_entries(self) -> Sequence[JournalEntry]:
    #     """Retrieve all categories."""
    #     query = select(JournalEntry)
    #     result = await self.db.execute(query)
    #     journal_entries = result.scalars().all()
    #     return journal_entries

    async def get_all_journal_entries(self) -> Sequence[JournalEntry]:
        query = (
            select(JournalEntry)
            .options(selectinload(JournalEntry.tags))
        )
        result = await self.db.execute(query)
        journal_entries = result.scalars().all()
        return journal_entries

    async def add_journal_entry(self, category: JournalEntry) -> JournalEntry:
        """Add a new category."""
        self.db.add(category)
        await self.db.commit()
        await self.db.refresh(category)
        return category

    # async def get_journal_entry_by_id(self, journal_entry_id: int) -> Optional[JournalEntry]:
    #     """Retrieve a category by its ID."""
    #     query = select(JournalEntry).filter(JournalEntry.id == journal_entry_id)
    #     result = await self.db.execute(query)
    #     journal_entry = result.scalar_one_or_none()
    #     return journal_entry


    async def get_journal_entry_by_id(self, journal_entry_id: int) -> Optional[JournalEntry]:
        query = (
            select(JournalEntry)
            .options(selectinload(JournalEntry.tags))
            .filter(JournalEntry.id == journal_entry_id)
        )
        result = await self.db.execute(query)
        journal_entry = result.scalar_one_or_none()
        return journal_entry

    async def get_journal_entry_by_content(self, string: str) -> Optional[JournalEntry]:
        query = select(JournalEntry).filter(JournalEntry.content.ilike(f"%{string}%"))
        result = await self.db.execute(query)
        return result.scalars().first()

    async def update_journal_entry_by_id(self, journal_entry_id: int, updated_data: dict) -> Optional[JournalEntry]:
        query = select(JournalEntry).filter(JournalEntry.id == journal_entry_id)
        result = await self.db.execute(query)
        journal_entry_entry = result.scalar_one_or_none()

        if not journal_entry_entry:
            return None

        for key, value in updated_data.items():
            setattr(journal_entry_entry, key, value)

        self.db.add(journal_entry_entry)
        await self.db.commit()
        await self.db.refresh(journal_entry_entry)
        return journal_entry_entry

    async def delete_journal_entry_by_id(self, journal_entry_id: int) -> bool:
        query = select(JournalEntry).filter(JournalEntry.id == journal_entry_id)
        result = await self.db.execute(query)
        journal_entry_entry = result.scalar_one_or_none()
        if not journal_entry_entry:
            return False
        await self.db.delete(journal_entry_entry)
        await self.db.commit()
        return True
