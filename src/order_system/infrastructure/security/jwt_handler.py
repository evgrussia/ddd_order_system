import jwt
from typing import Optional, Dict, Any
import uuid
from datetime import datetime, timedelta
from jwt import PyJWTError


class JWTHandler:
    """Обработчик JWT токенов"""

    def __init__(self, secret_key: str, algorithm: str = "HS256", access_token_expire_minutes: int = 30):
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expire_minutes = access_token_expire_minutes

    def create_access_token(self, data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
        """Создание JWT токена"""
        to_encode = data.copy()

        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=self.access_token_expire_minutes)

        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)
        return encoded_jwt

    def verify_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Верификация JWT токена"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except PyJWTError:
            return None

    def create_user_access_token(self, user_id: uuid.UUID, username: str, email: str,
                                 is_superuser: bool = False) -> str:
        """Создание токена для пользователя"""
        data = {
            "sub": str(user_id),
            "username": username,
            "email": email,
            "is_superuser": is_superuser,
            "type": "access"
        }
        return self.create_access_token(data)

    def get_user_id_from_token(self, token: str) -> Optional[uuid.UUID]:
        """Получение user_id из токена"""
        payload = self.verify_token(token)
        if payload and "sub" in payload:
            try:
                return uuid.UUID(payload["sub"])
            except ValueError:
                return None
        return None