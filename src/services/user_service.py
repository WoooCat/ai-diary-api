from typing import Optional

from src.repositories.abstract.abstract_user_repository import AbstractUserRepository
from src.infrastructure.db.models.models import User
from src.exceptions.exceptions import BaseAppException
from src.security.hashing import Hash


class UserNotFoundError(BaseAppException):
    def __init__(self, user_id: int):
        super().__init__(
            message=f"User with ID {user_id} not found.",
            status_code=404
        )


class UserService:
    """Service for handling business logic related to User."""

    def __init__(self, user_repo: AbstractUserRepository):
        self.user_repo = user_repo

    async def create_user(self, user_data: dict) -> User:
        # У реальному застосунку: user_data["password"] = hash_password(...)
        if "password" in user_data:
            user_data["password"] = Hash.bcrypt(user_data["password"])
        new_user = User(**user_data)
        return await self.user_repo.create_user(new_user)

    async def get_user_by_id(self, user_id: int) -> User:
        user = await self.user_repo.get_user_by_id(user_id)
        if not user:
            raise UserNotFoundError(user_id)
        return user

    async def get_all_users(self):
        return await self.user_repo.get_all_users()

    async def update_user(self, user_id: int, updated_data: dict) -> User:
        if "password" in updated_data:
            updated_data["password"] = Hash.bcrypt(updated_data["password"])

        user = await self.user_repo.update_user(user_id, updated_data)
        if not user:
            raise UserNotFoundError(user_id)
        return user

    async def delete_user(self, user_id: int) -> bool:
        success = await self.user_repo.delete_user(user_id)
        if not success:
            raise UserNotFoundError(user_id)
        return True

    async def get_user_by_email(self, email: str) -> User:
        user = await self.user_repo.get_user_by_email(email)
        return user  # або підняти помилку, якщо не знайдений, залежить від логіки

    async def get_user_by_username(self, username: str) -> Optional[User]:
        return await self.user_repo.get_user_by_username(username)