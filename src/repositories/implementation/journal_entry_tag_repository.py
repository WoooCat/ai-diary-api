from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from src.infrastructure.db.models.models import JournalEntryTag
from src.repositories.abstract.abstract_journal_entry_tag_repository import AbstractJournalEntryTagRepository


class JournalEntryTagRepository(AbstractJournalEntryTagRepository):
    """Concrete implementation of JournalEntryTag repository using SQLAlchemy Database."""

    def __init__(self, db: AsyncSession):
        self.db = db


    async def create_tag(self, tag: JournalEntryTag) -> JournalEntryTag:
        self.db.add(tag)
        await self.db.commit()
        await self.db.refresh(tag)
        return tag


    async def get_tag_by_id(self, tag_id: int) -> Optional[JournalEntryTag]:
        query = select(JournalEntryTag).filter(JournalEntryTag.id == tag_id)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()


    async def get_tags_by_entry_id(self, entry_id: int) -> List[JournalEntryTag]:
        query = select(JournalEntryTag).filter(JournalEntryTag.journal_entry_id == entry_id)
        result = await self.db.execute(query)
        return result.scalars().all()


    async def update_tag(self, tag_id: int, updated_data: dict) -> Optional[JournalEntryTag]:
        query = select(JournalEntryTag).filter(JournalEntryTag.id == tag_id)
        result = await self.db.execute(query)
        tag = result.scalar_one_or_none()
        if not tag:
            return None

        for field, value in updated_data.items():
            setattr(tag, field, value)

        self.db.add(tag)
        await self.db.commit()
        await self.db.refresh(tag)
        return tag


    async def delete_tag(self, tag_id: int) -> bool:
        query = select(JournalEntryTag).filter(JournalEntryTag.id == tag_id)
        result = await self.db.execute(query)
        tag = result.scalar_one_or_none()
        if not tag:
            return False

        await self.db.delete(tag)
        await self.db.commit()
        return True
