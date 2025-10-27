import uuid
from datetime import datetime
from typing import Optional
from .base import DomainEntity


class User(DomainEntity):
    """Сущность пользователя системы"""

    def __init__(
            self,
            id: uuid.UUID,
            email: str,
            username: str,
            hashed_password: str,
            first_name: str,
            last_name: str,
            is_active: bool = True,
            is_superuser: bool = False,
            created_at: Optional[datetime] = None,
            last_login: Optional[datetime] = None
    ):
        super().__init__(id)
        self.email = email
        self.username = username
        self.hashed_password = hashed_password
        self.first_name = first_name
        self.last_name = last_name
        self.is_active = is_active
        self.is_superuser = is_superuser
        self.created_at = created_at or datetime.utcnow()
        self.last_login = last_login

    def update_last_login(self) -> None:
        """Обновить время последнего входа"""
        self.last_login = datetime.utcnow()

    def deactivate(self) -> None:
        """Деактивировать пользователя"""
        self.is_active = False

    def activate(self) -> None:
        """Активировать пользователя"""
        self.is_active = True

    def change_password(self, new_hashed_password: str) -> None:
        """Изменить пароль"""
        self.hashed_password = new_hashed_password

    def update_profile(self, first_name: str, last_name: str, email: str) -> None:
        """Обновить профиль пользователя"""
        self.first_name = first_name
        self.last_name = last_name
        self.email = email

    @property
    def full_name(self) -> str:
        """Полное имя пользователя"""
        return f"{self.first_name} {self.last_name}"

    def __repr__(self):
        return f"User(id={self.id}, username='{self.username}', email='{self.email}')"