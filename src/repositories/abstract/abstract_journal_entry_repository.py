from abc import ABC, abstractmethod
from typing import List, Optional

from src.infrastructure.db.models.models import JournalEntry


class AbstractJournalEntryRepository(ABC):
    """Abstract base class for JournalEntry repository."""

    @abstractmethod
    async def get_all_journal_entries(self) -> List[JournalEntry]:
        pass

    @abstractmethod
    async def add_journal_entry(self, journal_entry_data: JournalEntry) -> JournalEntry:
        pass

    @abstractmethod
    async def get_journal_entry_by_id(self, journal_entry_id: int) -> Optional[JournalEntry]:
        pass

    @abstractmethod
    async def get_journal_entry_by_content(self, journal_entry_name: str) -> Optional[JournalEntry]:
        pass

    @abstractmethod
    async def update_journal_entry_by_id(
        self, journal_entry_id: int, updated_data: dict
    ) -> Optional[JournalEntry]:
        pass

    @abstractmethod
    async def delete_journal_entry_by_id(self, journal_entry_id: int) -> bool:
        pass
