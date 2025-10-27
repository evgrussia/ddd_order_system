from passlib.context import CryptContext
from typing import Union


class PasswordHasher:
    """Сервис для хеширования и верификации паролей"""

    def __init__(self):
        # Используем bcrypt как основной алгоритм, с fallback на argon2
        self.pwd_context = CryptContext(
            schemes=["bcrypt", "argon2"],
            deprecated="auto"
        )

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Верификация пароля"""
        return self.pwd_context.verify(plain_password, hashed_password)

    def get_password_hash(self, password: str) -> str:
        """Хеширование пароля"""
        return self.pwd_context.hash(password)

    def needs_rehash(self, hashed_password: str) -> bool:
        """Проверка необходимости перехеширования"""
        return self.pwd_context.needs_update(hashed_password)