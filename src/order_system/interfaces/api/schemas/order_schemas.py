from pydantic import BaseModel, ConfigDict
import uuid
from datetime import datetime
from typing import List, Optional
from ....domain.aggregates.order import OrderStatus


class OrderItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    product_id: uuid.UUID
    product_name: str
    unit_price: float
    quantity: int
    total_price: float


class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    customer_id: uuid.UUID
    status: OrderStatus
    total_amount: float
    item_count: int
    items: List[OrderItemResponse]
    created_at: datetime
    updated_at: datetime


class OrderStatusResponse(BaseModel):
    order_id: uuid.UUID
    status: OrderStatus


class OrderCreateRequest(BaseModel):
    customer_id: uuid.UUID
    street: str
    city: str
    postal_code: str
    country: str


class AddItemRequest(BaseModel):
    product_id: uuid.UUID
    quantity: int