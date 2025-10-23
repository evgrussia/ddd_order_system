from typing import Optional, List
import uuid
from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession
from ...domain.aggregates.order import Order, OrderStatus
from ...domain.entities.order_item import OrderItem
from ...domain.value_objects.address import Address
from ...domain.value_objects.money import Money
from ...domain.value_objects.product_id import ProductId
from ..database.models import OrderModel, OrderItemModel
from .base import OrderRepository


class PostgreSQLOrderRepository(OrderRepository):
    """Реализация репозитория заказов с PostgreSQL"""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, order_id: uuid.UUID) -> Optional[Order]:
        """Получить заказ по ID"""
        stmt = select(OrderModel).where(OrderModel.id == order_id)
        result = await self.session.execute(stmt)
        order_model = result.scalar_one_or_none()

        if not order_model:
            return None

        return await self._to_domain_entity(order_model)

    async def save(self, order: Order) -> None:
        """Сохранить заказ (create или update)"""
        stmt = select(OrderModel).where(OrderModel.id == order.id)
        result = await self.session.execute(stmt)
        existing_order = result.scalar_one_or_none()

        if existing_order:
            # Update existing order
            await self._update_order(existing_order, order)
        else:
            # Create new order
            await self._create_order(order)

    async def find_by_customer(self, customer_id: uuid.UUID) -> List[Order]:
        """Найти заказы по customer_id"""
        stmt = select(OrderModel).where(OrderModel.customer_id == customer_id)
        result = await self.session.execute(stmt)
        order_models = result.scalars().all()

        orders = []
        for order_model in order_models:
            order = await self._to_domain_entity(order_model)
            orders.append(order)

        return orders

    async def find_pending_orders(self) -> List[Order]:
        """Найти все pending заказы"""
        stmt = select(OrderModel).where(OrderModel.status == "pending")
        result = await self.session.execute(stmt)
        order_models = result.scalars().all()

        orders = []
        for order_model in order_models:
            order = await self._to_domain_entity(order_model)
            orders.append(order)

        return orders

    async def delete(self, order_id: uuid.UUID) -> bool:
        """Удалить заказ"""
        stmt = delete(OrderModel).where(OrderModel.id == order_id)
        result = await self.session.execute(stmt)
        return result.rowcount > 0

    async def _create_order(self, order: Order) -> None:
        """Создать новый заказ в БД"""
        order_model = OrderModel(
            id=order.id,
            customer_id=order.customer_id,
            status=order.status.value,
            street=order.shipping_address.street,
            city=order.shipping_address.city,
            postal_code=order.shipping_address.postal_code,
            country=order.shipping_address.country,
            created_at=order.created_at,
            updated_at=order.updated_at
        )

        # Добавляем элементы заказа
        for item in order.items:
            order_item = OrderItemModel(
                order_id=order.id,
                product_id=item.product_id.value,
                product_name=item.product_name,
                unit_price=float(item.unit_price.amount),
                quantity=item.quantity
            )
            order_model.items.append(order_item)

        self.session.add(order_model)
        await self.session.flush()

    async def _update_order(self, order_model: OrderModel, order: Order) -> None:
        """Обновить существующий заказ в БД"""
        # Обновляем основные поля
        order_model.status = order.status.value
        order_model.street = order.shipping_address.street
        order_model.city = order.shipping_address.city
        order_model.postal_code = order.shipping_address.postal_code
        order_model.country = order.shipping_address.country
        order_model.updated_at = order.updated_at

        # Удаляем старые элементы заказа
        for item in order_model.items:
            await self.session.delete(item)

        # Добавляем новые элементы заказа
        for item in order.items:
            order_item = OrderItemModel(
                order_id=order.id,
                product_id=item.product_id.value,
                product_name=item.product_name,
                unit_price=float(item.unit_price.amount),
                quantity=item.quantity
            )
            order_model.items.append(order_item)

    async def _to_domain_entity(self, order_model: OrderModel) -> Order:
        """Преобразовать модель БД в доменную сущность"""
        # Создаем Value Objects
        address = Address(
            street=order_model.street,
            city=order_model.city,
            postal_code=order_model.postal_code,
            country=order_model.country
        )

        # Создаем агрегат Order
        order = Order(
            id=order_model.id,
            customer_id=order_model.customer_id,
            shipping_address=address
        )

        # Восстанавливаем статус
        order.status = OrderStatus(order_model.status)
        order.created_at = order_model.created_at
        order.updated_at = order_model.updated_at

        # Восстанавливаем элементы заказа
        for item_model in order_model.items:
            order_item = OrderItem(
                product_id=ProductId(item_model.product_id),
                product_name=item_model.product_name,
                unit_price=Money(item_model.unit_price),
                quantity=item_model.quantity
            )
            # Добавляем напрямую в приватную коллекцию (через reflection для простоты)
            order._Order__items.append(order_item)

        return order