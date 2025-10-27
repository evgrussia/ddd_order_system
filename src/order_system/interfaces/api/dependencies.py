from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession

from ...domain.entities.user import User
from ...infrastructure.database.connection import get_db
from ...infrastructure.repositories.order_repository import PostgreSQLOrderRepository
from ...infrastructure.repositories.product_repository import PostgreSQLProductRepository
from ...domain.services.order_pricing_service import OrderPricingService
from ...application.services.order_application_service import OrderApplicationService
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import os
from ...infrastructure.repositories.user_repository import PostgreSQLUserRepository
from ...infrastructure.security.password_hasher import PasswordHasher
from ...infrastructure.security.jwt_handler import JWTHandler
from ...application.services.user_application_service import UserApplicationService

# Security
security = HTTPBearer()

# Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

async def get_order_repository(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> PostgreSQLOrderRepository:
    """ dependency для репозитория заказов"""
    return PostgreSQLOrderRepository(db)

async def get_product_repository(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> PostgreSQLProductRepository:
    """ dependency для репозитория продуктов"""
    return PostgreSQLProductRepository(db)

async def get_pricing_service() -> OrderPricingService:
    """ dependency для сервиса pricing"""
    return OrderPricingService()

async def get_order_service(
    order_repo: Annotated[PostgreSQLOrderRepository, Depends(get_order_repository)],
    product_repo: Annotated[PostgreSQLProductRepository, Depends(get_product_repository)],
    pricing_service: Annotated[OrderPricingService, Depends(get_pricing_service)]
) -> OrderApplicationService:
    """ dependency для прикладного сервиса заказов"""
    return OrderApplicationService(order_repo, product_repo, pricing_service)


# Dependencies
async def get_password_hasher() -> PasswordHasher:
    return PasswordHasher()

async def get_jwt_handler() -> JWTHandler:
    return JWTHandler(
        secret_key=SECRET_KEY,
        algorithm=ALGORITHM,
        access_token_expire_minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

async def get_user_repository(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> PostgreSQLUserRepository:
    return PostgreSQLUserRepository(db)

async def get_user_service(
    user_repo: Annotated[PostgreSQLUserRepository, Depends(get_user_repository)],
    password_hasher: Annotated[PasswordHasher, Depends(get_password_hasher)],
    jwt_handler: Annotated[JWTHandler, Depends(get_jwt_handler)]
) -> UserApplicationService:
    return UserApplicationService(user_repo, password_hasher, jwt_handler)

async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
    user_service: Annotated[UserApplicationService, Depends(get_user_service)]
):
    """Зависимость для получения текущего пользователя"""
    token = credentials.credentials
    user = await user_service.get_current_user(token)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user

async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)]
):
    """Зависимость для получения активного пользователя"""
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

async def get_current_superuser(
    current_user: Annotated[User, Depends(get_current_active_user)]
):
    """Зависимость для получения суперпользователя"""
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions"
        )
    return current_user