from typing import List
from fastapi import APIRouter, Depends, status
from src.schemes.user_schemes import UserCreate, UserOut, UserUpdate
from src.services.user_service import UserService
from src.dependencies.service_dependencies import get_user_service


router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service),
):
    return await user_service.create_user(user_data.dict())


@router.get("/{user_id}", response_model=UserOut)
async def get_user_by_id(
    user_id: int,
    user_service: UserService = Depends(get_user_service),
):
    return await user_service.get_user_by_id(user_id)


@router.get("/", response_model=List[UserOut])
async def get_all_users(
    user_service: UserService = Depends(get_user_service),
):
    return await user_service.get_all_users()


@router.patch("/{user_id}", response_model=UserOut)
async def update_user(
    user_id: int,
    user_data: UserUpdate,
    user_service: UserService = Depends(get_user_service),
):
    return await user_service.update_user(user_id, user_data.dict(exclude_unset=True))


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    user_service: UserService = Depends(get_user_service),
):
    await user_service.delete_user(user_id)
