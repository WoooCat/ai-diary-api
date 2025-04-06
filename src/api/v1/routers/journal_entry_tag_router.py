from typing import List
from fastapi import APIRouter, Depends, status
from src.schemes.journal_entry_tag_schemes import (
    JournalEntryTagCreate,
    JournalEntryTagOut
)
from src.services.journal_entry_tag_service import JournalEntryTagService
from src.dependencies.service_dependencies import get_journal_entry_tag_service


router = APIRouter(prefix="/journal_entry_tags", tags=["journal_entry_tags"])


@router.post("/", response_model=JournalEntryTagOut, status_code=status.HTTP_201_CREATED)
async def create_tag(
    tag_data: JournalEntryTagCreate,
    journal_entry_tag_service: JournalEntryTagService = Depends(get_journal_entry_tag_service),
):
    return await journal_entry_tag_service.create_tag(tag_data.dict())


@router.get("/{tag_id}", response_model=JournalEntryTagOut)
async def get_tag_by_id(
    tag_id: int,
    journal_entry_tag_service: JournalEntryTagService = Depends(get_journal_entry_tag_service),
):
    return await journal_entry_tag_service.get_tag_by_id(tag_id)


@router.get("/by_entry/{entry_id}", response_model=List[JournalEntryTagOut])
async def get_tags_by_entry(
    entry_id: int,
    journal_entry_tag_service: JournalEntryTagService = Depends(get_journal_entry_tag_service),
):
    return await journal_entry_tag_service.get_tags_by_entry_id(entry_id)


@router.patch("/{tag_id}", response_model=JournalEntryTagOut)
async def update_tag(
    tag_id: int,
    tag_data: JournalEntryTagCreate,  # або можна зробити окрему схему JournalEntryTagUpdate
    journal_entry_tag_service: JournalEntryTagService = Depends(get_journal_entry_tag_service),
):
    return await journal_entry_tag_service.update_tag(tag_id, tag_data.dict())


@router.delete("/{tag_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_tag(
    tag_id: int,
    journal_entry_tag_service: JournalEntryTagService = Depends(get_journal_entry_tag_service),
):
    await journal_entry_tag_service.delete_tag(tag_id)
