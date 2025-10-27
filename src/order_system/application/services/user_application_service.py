import uuid
from typing import Optional, Dict, Any
from ...domain.entities.user import User
from ...domain.services.auth_service import AuthService
from ...infrastructure.repositories.base import UserRepository
from ...infrastructure.security.password_hasher import PasswordHasher
from ...infrastructure.security.jwt_handler import JWTHandler


class UserApplicationService:
    """Прикладной сервис для операций с пользователями"""

    def __init__(
            self,
            user_repository: UserRepository,
            password_hasher: PasswordHasher,
            jwt_handler: JWTHandler
    ):
        self.user_repository = user_repository
        self.password_hasher = password_hasher
        self.jwt_handler = jwt_handler

    async def register_user(
            self,
            email: str,
            username: str,
            password: str,
            first_name: str,
            last_name: str
    ) -> uuid.UUID:
        """Регистрация нового пользователя"""
        # Проверяем, не существует ли уже пользователь с таким email или username
        existing_user = await self.user_repository.get_by_email(email)
        if existing_user:
            raise ValueError("User with this email already exists")

        existing_user = await self.user_repository.get_by_username(username)
        if existing_user:
            raise ValueError("User with this username already exists")

        # Хешируем пароль
        hashed_password = self.password_hasher.get_password_hash(password)

        # Создаем пользователя
        user_id = uuid.uuid4()
        user = User(
            id=user_id,
            email=email,
            username=username,
            hashed_password=hashed_password,
            first_name=first_name,
            last_name=last_name
        )

        await self.user_repository.save(user)
        return user_id

    async def authenticate_user(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        """Аутентификация пользователя"""
        # Ищем пользователя по username или email
        user = await self.user_repository.get_by_username(username)
        if not user:
            user = await self.user_repository.get_by_email(username)

        if not user or not user.is_active:
            return None

        # Проверяем пароль
        if not self.password_hasher.verify_password(password, user.hashed_password):
            return None

        # Обновляем время последнего входа
        user.update_last_login()
        await self.user_repository.save(user)

        # Создаем токен
        access_token = self.jwt_handler.create_user_access_token(
            user_id=user.id,
            username=user.username,
            email=user.email,
            is_superuser=user.is_superuser
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "is_superuser": user.is_superuser
            }
        }

    async def get_current_user(self, token: str) -> Optional[User]:
        """Получить текущего пользователя по токену"""
        user_id = self.jwt_handler.get_user_id_from_token(token)
        if not user_id:
            return None

        return await self.user_repository.get_by_id(user_id)

    async def change_password(self, user_id: uuid.UUID, current_password: str, new_password: str) -> bool:
        """Смена пароля пользователя"""
        user = await self.user_repository.get_by_id(user_id)
        if not user:
            return False

        # Проверяем текущий пароль
        if not self.password_hasher.verify_password(current_password, user.hashed_password):
            return False

        # Хешируем новый пароль
        new_hashed_password = self.password_hasher.get_password_hash(new_password)
        user.change_password(new_hashed_password)
        await self.user_repository.save(user)

        return True

    async def update_profile(
            self,
            user_id: uuid.UUID,
            first_name: str,
            last_name: str,
            email: str
    ) -> bool:
        """Обновление профиля пользователя"""
        user = await self.user_repository.get_by_id(user_id)
        if not user:
            return False

        # Проверяем, не занят ли email другим пользователем
        if email != user.email:
            existing_user = await self.user_repository.get_by_email(email)
            if existing_user:
                return False

        user.update_profile(first_name, last_name, email)
        await self.user_repository.save(user)
        return True