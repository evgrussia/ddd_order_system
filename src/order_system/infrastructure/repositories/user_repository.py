from typing import Optional, List
import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from ...domain.entities.user import User
from ..database.models import UserModel
from .base import UserRepository


class PostgreSQLUserRepository(UserRepository):
    """Реализация репозитория пользователей с PostgreSQL"""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, user_id: uuid.UUID) -> Optional[User]:
        """Получить пользователя по ID"""
        stmt = select(UserModel).where(UserModel.id == user_id)
        result = await self.session.execute(stmt)
        user_model = result.scalar_one_or_none()

        if not user_model:
            return None

        return self._to_domain_entity(user_model)

    async def get_by_email(self, email: str) -> Optional[User]:
        """Получить пользователя по email"""
        stmt = select(UserModel).where(UserModel.email == email)
        result = await self.session.execute(stmt)
        user_model = result.scalar_one_or_none()

        if not user_model:
            return None

        return self._to_domain_entity(user_model)

    async def get_by_username(self, username: str) -> Optional[User]:
        """Получить пользователя по username"""
        stmt = select(UserModel).where(UserModel.username == username)
        result = await self.session.execute(stmt)
        user_model = result.scalar_one_or_none()

        if not user_model:
            return None

        return self._to_domain_entity(user_model)

    async def save(self, user: User) -> None:
        """Сохранить пользователя (create или update)"""
        stmt = select(UserModel).where(UserModel.id == user.id)
        result = await self.session.execute(stmt)
        existing_user = result.scalar_one_or_none()

        if existing_user:
            await self._update_user(existing_user, user)
        else:
            await self._create_user(user)

    async def _create_user(self, user: User) -> None:
        """Создать нового пользователя в БД"""
        user_model = UserModel(
            id=user.id,
            email=user.email,
            username=user.username,
            hashed_password=user.hashed_password,
            first_name=user.first_name,
            last_name=user.last_name,
            is_active=user.is_active,
            is_superuser=user.is_superuser,
            created_at=user.created_at,
            last_login=user.last_login
        )

        self.session.add(user_model)
        await self.session.flush()

    async def _update_user(self, user_model: UserModel, user: User) -> None:
        """Обновить существующего пользователя в БД"""
        user_model.email = user.email
        user_model.username = user.username
        user_model.hashed_password = user.hashed_password
        user_model.first_name = user.first_name
        user_model.last_name = user.last_name
        user_model.is_active = user.is_active
        user_model.is_superuser = user.is_superuser
        user_model.last_login = user.last_login

    def _to_domain_entity(self, user_model: UserModel) -> User:
        """Преобразовать модель БД в доменную сущность"""
        return User(
            id=user_model.id,
            email=user_model.email,
            username=user_model.username,
            hashed_password=user_model.hashed_password,
            first_name=user_model.first_name,
            last_name=user_model.last_name,
            is_active=user_model.is_active,
            is_superuser=user_model.is_superuser,
            created_at=user_model.created_at,
            last_login=user_model.last_login
        )