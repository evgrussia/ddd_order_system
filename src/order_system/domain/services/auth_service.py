from typing import Optional, Tuple
import uuid
from datetime import datetime, timedelta
from ...domain.entities.user import User


class AuthService:
    """Доменный сервис для логики аутентификации"""

    def __init__(self, secret_key: str, algorithm: str = "HS256", access_token_expire_minutes: int = 30):
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expire_minutes = access_token_expire_minutes

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Верификация пароля (реализация в инфраструктурном слое)"""
        raise NotImplementedError("Should be implemented in infrastructure layer")

    def get_password_hash(self, password: str) -> str:
        """Хеширование пароля (реализация в инфраструктурном слое)"""
        raise NotImplementedError("Should be implemented in infrastructure layer")

    def create_access_token(self, user: User) -> str:
        """Создание JWT токена (реализация в инфраструктурном слое)"""
        raise NotImplementedError("Should be implemented in infrastructure layer")

    def verify_access_token(self, token: str) -> Optional[uuid.UUID]:
        """Верификация JWT токена (реализация в инфраструктурном слое)"""
        raise NotImplementedError("Should be implemented in infrastructure layer")

    def authenticate_user(self, user: Optional[User], password: str) -> bool:
        """Аутентификация пользователя"""
        if not user:
            return False
        if not user.is_active:
            return False
        return self.verify_password(password, user.hashed_password)