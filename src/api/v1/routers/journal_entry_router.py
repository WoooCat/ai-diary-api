from typing import List
from fastapi import APIRouter, Depends, status

from src.auth.oauth2 import get_current_user
from src.schemes.journal_entry_schemes import JournalEntryCreate, JournalEntryOut
from src.dependencies.service_dependencies import get_journal_entry_repository, get_journal_entry_service
from src.services.journal_entry_service import JournalEntryService
from src.infrastructure.db.models.models import User


router = APIRouter(prefix="/journal_entry", tags=["journal_entry"])


@router.get("/entries/", response_model=List[JournalEntryOut])
async def get_all_entries(
    journal_entry_service: JournalEntryService = Depends(get_journal_entry_repository),
):
    journal_entries = await journal_entry_service.get_all_journal_entries()
    return journal_entries


@router.post(
    "/entries/", response_model=JournalEntryOut, status_code=status.HTTP_201_CREATED
)
async def add_entry(
    journal_entry_data: JournalEntryCreate,
    journal_entry_service: JournalEntryService = Depends(get_journal_entry_service),
    current_user: User = Depends(get_current_user)
):
    entry_dict = journal_entry_data.dict()
    entry_dict["user_id"] = current_user.id
    return await journal_entry_service.add_journal_entry(entry_dict)


@router.get("/entries/{entry_id}", response_model=JournalEntryOut)
async def get_entry_by_id(
    entry_id: int,
    journal_entry_service: JournalEntryService = Depends(get_journal_entry_service),
):
    journal_entry = await journal_entry_service.get_journal_entry_by_id(entry_id)
    return journal_entry


@router.patch("/entries/{entry_id}", response_model=JournalEntryOut)
async def update_entry(
    entry_id: int,
    journal_entry_data: JournalEntryCreate,
    journal_entry_service: JournalEntryService = Depends(get_journal_entry_service),
):
    updated = await journal_entry_service.update_journal_entry_by_id(entry_id, journal_entry_data.dict())
    return updated


@router.delete("/entries/{entry_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_entry(
    entry_id: int,
    journal_entry_service: JournalEntryService = Depends(get_journal_entry_service),
):
    await journal_entry_service.delete_journal_entry(entry_id)


@router.get("/entries/search/")
async def search_entry_by_name(
    name: str,
    journal_entry_service: JournalEntryService = Depends(get_journal_entry_service),
):
    return await journal_entry_service.find_journal_entry_by_content(name)

