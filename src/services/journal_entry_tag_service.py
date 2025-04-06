from typing import List
from src.exceptions.exceptions import BaseAppException
from src.infrastructure.db.models.models import JournalEntryTag
from src.repositories.abstract.abstract_journal_entry_tag_repository import AbstractJournalEntryTagRepository


class JournalEntryTagNotFoundError(BaseAppException):
    """Exception raised when a requested journal_entry_tag is not found."""
    def __init__(self, tag_id: int):
        super().__init__(
            message=f"Tag with ID {tag_id} not found.",
            status_code=404
        )


class JournalEntryTagService:
    """Service for handling business logic related to JournalEntryTag."""

    def __init__(self, tag_repo: AbstractJournalEntryTagRepository):
        self.tag_repo = tag_repo

    async def create_tag(self, tag_data: dict) -> JournalEntryTag:
        new_tag = JournalEntryTag(**tag_data)
        return await self.tag_repo.create_tag(new_tag)

    async def get_tag_by_id(self, tag_id: int) -> JournalEntryTag:
        tag = await self.tag_repo.get_tag_by_id(tag_id)
        if not tag:
            raise JournalEntryTagNotFoundError(tag_id)
        return tag

    async def get_tags_by_entry_id(self, entry_id: int) -> List[JournalEntryTag]:
        return await self.tag_repo.get_tags_by_entry_id(entry_id)

    async def update_tag(self, tag_id: int, updated_data: dict) -> JournalEntryTag:
        tag = await self.tag_repo.update_tag(tag_id, updated_data)
        if not tag:
            raise JournalEntryTagNotFoundError(tag_id)
        return tag

    async def delete_tag(self, tag_id: int) -> bool:
        success = await self.tag_repo.delete_tag(tag_id)
        if not success:
            raise JournalEntryTagNotFoundError(tag_id)
        return True
