from fastapi import APIRouter, HTTPException, Depends, status
import uuid
from typing import List, Annotated
from ....application.services.order_application_service import OrderApplicationService
from ....domain.value_objects.address import Address
from ....domain.entities.user import User
from ..schemas.order_schemas import (
    OrderCreateRequest,
    OrderResponse,
    OrderStatusResponse,
    AddItemRequest
)
from ..dependencies import (
    get_order_service,
    get_current_active_user
)

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
async def create_order(
        request: OrderCreateRequest,
        current_user: Annotated[User, Depends(get_current_active_user)],
        order_service: OrderApplicationService = Depends(get_order_service)
):
    """Создать новый заказ (требуется аутентификация)"""
    try:
        # Используем ID текущего пользователя как customer_id
        address = Address(
            street=request.street,
            city=request.city,
            postal_code=request.postal_code,
            country=request.country
        )

        order_id = await order_service.create_order(current_user.id, address)
        order = await order_service.get_order_details(order_id)

        return OrderResponse.model_validate(order)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/{order_id}/items", response_model=OrderResponse)
async def add_item_to_order(
        order_id: uuid.UUID,
        request: AddItemRequest,
        order_service: OrderApplicationService = Depends(get_order_service)
):
    """Добавить товар в заказ"""
    try:
        await order_service.add_item_to_order(order_id, request.product_id, request.quantity)
        order = await order_service.get_order_details(order_id)

        return OrderResponse.model_validate(order)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/{order_id}/confirm", response_model=OrderStatusResponse)
async def confirm_order(
        order_id: uuid.UUID,
        order_service: OrderApplicationService = Depends(get_order_service)
):
    """Подтвердить заказ"""
    try:
        await order_service.confirm_order(order_id)
        order = await order_service.get_order_details(order_id)

        return OrderStatusResponse(
            order_id=order_id,
            status=order.status
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/{order_id}", response_model=OrderResponse)
async def get_order(
        order_id: uuid.UUID,
        order_service: OrderApplicationService = Depends(get_order_service)
):
    """Получить информацию о заказе"""
    try:
        order = await order_service.get_order_details(order_id)
        return OrderResponse.model_validate(order)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/customer/{customer_id}", response_model=List[OrderResponse])
async def get_customer_orders(
        customer_id: uuid.UUID,
        order_service: OrderApplicationService = Depends(get_order_service)
):
    """Получить все заказы клиента"""
    orders = await order_service.get_customer_orders(customer_id)
    return [OrderResponse.model_validate(order) for order in orders]


@router.get("/me", response_model=List[OrderResponse])
async def get_my_orders(
    current_user: Annotated[User, Depends(get_current_active_user)],
    order_service: OrderApplicationService = Depends(get_order_service)
):
    """Получить заказы текущего пользователя"""
    orders = await order_service.get_customer_orders(current_user.id)
    return [OrderResponse.model_validate(order) for order in orders]