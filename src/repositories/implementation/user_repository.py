from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from src.infrastructure.db.models.models import User
from src.repositories.abstract.abstract_user_repository import AbstractUserRepository


class UserRepository(AbstractUserRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_user(self, user: User) -> User:
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def get_user_by_id(self, user_id: int) -> Optional[User]:
        query = (
            select(User)
            .options(selectinload(User.items))  # Підтягуємо JournalEntry
            .filter(User.id == user_id)
        )
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def get_user_by_email(self, email: str) -> Optional[User]:
        query = (
            select(User)
            .options(selectinload(User.items))
            .filter(User.email == email)
        )
        result = await self.db.execute(query)
        return result.scalar_one_or_none()

    async def get_all_users(self) -> List[User]:
        query = (
            select(User)
            .options(selectinload(User.items))
        )
        result = await self.db.execute(query)
        return result.scalars().all()

    async def update_user(self, user_id: int, updated_data: dict) -> Optional[User]:
        query = select(User).filter(User.id == user_id)
        result = await self.db.execute(query)
        user = result.scalar_one_or_none()
        if not user:
            return None

        for key, value in updated_data.items():
            setattr(user, key, value)

        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def delete_user(self, user_id: int) -> bool:
        query = select(User).filter(User.id == user_id)
        result = await self.db.execute(query)
        user = result.scalar_one_or_none()
        if not user:
            return False
        await self.db.delete(user)
        await self.db.commit()
        return True

    async def get_user_by_username(self, username: str) -> Optional[User]:
        query = select(User).filter(User.username == username)
        result = await self.db.execute(query)
        return result.scalar_one_or_none()
