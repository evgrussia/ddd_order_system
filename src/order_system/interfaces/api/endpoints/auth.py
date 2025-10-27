from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
import uuid

from ....application.services.user_application_service import UserApplicationService
from ..schemas.auth_schemas import (
    UserCreate,
    UserResponse,
    Token,
    UserProfileUpdate,
    ChangePasswordRequest
)
from ..dependencies import (
    get_user_service,
    get_current_active_user,
    get_current_superuser
)
from ....domain.entities.user import User

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
        user_data: UserCreate,
        user_service: UserApplicationService = Depends(get_user_service)
):
    """Регистрация нового пользователя"""
    try:
        user_id = await user_service.register_user(
            email=user_data.email,
            username=user_data.username,
            password=user_data.password,
            first_name=user_data.first_name,
            last_name=user_data.last_name
        )

        # Получаем созданного пользователя для ответа
        user = await user_service.user_repository.get_by_id(user_id)
        return UserResponse.model_validate(user)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.post("/login", response_model=Token)
async def login(
        form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
        user_service: UserApplicationService = Depends(get_user_service)
):
    """Аутентификация пользователя и получение токена"""
    auth_result = await user_service.authenticate_user(
        username=form_data.username,
        password=form_data.password
    )

    if not auth_result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return Token(
        access_token=auth_result["access_token"],
        token_type=auth_result["token_type"]
    )


@router.get("/me", response_model=UserResponse)
async def read_users_me(
        current_user: Annotated[User, Depends(get_current_active_user)]
):
    """Получить информацию о текущем пользователе"""
    return UserResponse.model_validate(current_user)


@router.put("/me/profile", response_model=UserResponse)
async def update_profile(
        profile_data: UserProfileUpdate,
        current_user: Annotated[User, Depends(get_current_active_user)],
        user_service: UserApplicationService = Depends(get_user_service)
):
    """Обновить профиль текущего пользователя"""
    success = await user_service.update_profile(
        user_id=current_user.id,
        first_name=profile_data.first_name,
        last_name=profile_data.last_name,
        email=profile_data.email
    )

    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Получаем обновленного пользователя
    updated_user = await user_service.user_repository.get_by_id(current_user.id)
    return UserResponse.model_validate(updated_user)


@router.post("/me/change-password")
async def change_password(
        password_data: ChangePasswordRequest,
        current_user: Annotated[User, Depends(get_current_active_user)],
        user_service: UserApplicationService = Depends(get_user_service)
):
    """Смена пароля текущего пользователя"""
    success = await user_service.change_password(
        user_id=current_user.id,
        current_password=password_data.current_password,
        new_password=password_data.new_password
    )

    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Current password is incorrect"
        )

    return {"message": "Password changed successfully"}


@router.get("/admin/users", response_model=list[UserResponse])
async def list_users(
        current_user: Annotated[User, Depends(get_current_superuser)],
        user_service: UserApplicationService = Depends(get_user_service),
        skip: int = 0,
        limit: int = 100
):
    """Получить список пользователей (только для админов)"""
    # В реальном приложении здесь была бы пагинация
    # Для примера возвращаем пустой список
    return []