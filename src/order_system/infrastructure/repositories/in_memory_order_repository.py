from typing import Optional, List, Dict
import uuid
from ...domain.aggregates.order import Order, OrderStatus
from .base import OrderRepository


class InMemoryOrderRepository(OrderRepository):
    """
    In-memory реализация репозитория заказов.
    В реальном приложении здесь была бы работа с БД.
    """

    def __init__(self):
        self._orders: Dict[uuid.UUID, Order] = {}

    def get_by_id(self, order_id: uuid.UUID) -> Optional[Order]:
        return self._orders.get(order_id)

    def save(self, order: Order) -> None:
        self._orders[order.id] = order

    def find_by_customer(self, customer_id: uuid.UUID) -> List[Order]:
        return [
            order for order in self._orders.values()
            if order.customer_id == customer_id
        ]

    def find_pending_orders(self) -> List[Order]:
        return [
            order for order in self._orders.values()
            if order.status == OrderStatus.PENDING
        ]

    def delete(self, order_id: uuid.UUID) -> bool:
        """Удалить заказ (для тестирования)"""
        if order_id in self._orders:
            del self._orders[order_id]
            return True
        return False