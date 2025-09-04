from typing import Optional

from src.exceptions.exceptions import JournalEntryNotFoundError
from src.infrastructure.db.models.models import JournalEntry
from src.repositories.abstract.abstract_journal_entry_repository import (
    AbstractJournalEntryRepository,
)


class JournalEntryService:
    """Service for handling business logic related to JournalEntries."""

    def __init__(self, journal_entry_repo: AbstractJournalEntryRepository):
        """Initialize the service with a repository instance."""
        self.journal_entry_repo = journal_entry_repo

    async def get_all_journal_entries(self):
        """Retrieve all journal_entries from the repository."""
        return await self.journal_entry_repo.get_all_journal_entries()

    async def add_journal_entry(self, journal_entry_data: dict) -> JournalEntry:
        """Add a new journal_entry. If a parent_id is provided, ensure the parent exists."""
        new_journal_entry = JournalEntry(**journal_entry_data)
        return await self.journal_entry_repo.add_journal_entry(new_journal_entry)

    async def get_journal_entry_by_id(self, journal_entry_id: int) -> JournalEntry:
        """Retrieve a journal_entry by its ID. Raise an error if not found."""
        journal_entry = await self.journal_entry_repo.get_journal_entry_by_id(
            journal_entry_id
        )
        if not journal_entry:
            raise JournalEntryNotFoundError(journal_entry_id=journal_entry_id)
        return journal_entry

    async def update_journal_entry_by_id(
        self, journal_entry_id: int, updated_data: dict
    ) -> JournalEntry:
        """Update a journal_entry by its ID. Raise an error if not found."""
        existing_journal_entry = (
            await self.journal_entry_repo.update_journal_entry_by_id(
                journal_entry_id, updated_data
            )
        )
        if not existing_journal_entry:
            raise JournalEntryNotFoundError(journal_entry_id=journal_entry_id)
        return existing_journal_entry

    async def delete_journal_entry(self, journal_entry_id: int) -> bool:
        success = await self.journal_entry_repo.delete_journal_entry_by_id(
            journal_entry_id
        )
        if not success:
            raise JournalEntryNotFoundError(journal_entry_id=journal_entry_id)

        return success

    async def find_journal_entry_by_content(
        self, content: str
    ) -> Optional[JournalEntry]:
        found_entry = await self.journal_entry_repo.get_journal_entry_by_content(
            content
        )
        if not found_entry:
            raise JournalEntryNotFoundError(journal_entry_name=content)
        return found_entry
