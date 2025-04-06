from abc import ABC, abstractmethod
from typing import List, Optional
from src.infrastructure.db.models.models import JournalEntryTag

class AbstractJournalEntryTagRepository(ABC):
    """Abstract base class for JournalEntryTag repository."""

    @abstractmethod
    async def create_tag(self, tag: JournalEntryTag) -> JournalEntryTag:
        pass

    @abstractmethod
    async def get_tag_by_id(self, tag_id: int) -> Optional[JournalEntryTag]:
        pass

    @abstractmethod
    async def get_tags_by_entry_id(self, entry_id: int) -> List[JournalEntryTag]:
        pass

    @abstractmethod
    async def update_tag(self, tag_id: int, updated_data: dict) -> Optional[JournalEntryTag]:
        pass

    @abstractmethod
    async def delete_tag(self, tag_id: int) -> bool:
        pass
