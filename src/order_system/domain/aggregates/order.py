import uuid
from datetime import datetime
from enum import Enum
from typing import List, Optional
from ..entities.base import DomainEntity
from ..entities.order_item import OrderItem
from ..entities.product import Product
from ..value_objects.address import Address
from ..value_objects.money import Money
from ..value_objects.product_id import ProductId
from ..exceptions import InvalidOrderOperation


class OrderStatus(Enum):
    """Статусы заказа"""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PAID = "paid"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class Order(DomainEntity):
    """
    Агрегат Order - корень агрегата для заказа.
    Управляет своими OrderItem и обеспечивает инварианты.
    """

    def __init__(
            self,
            id: uuid.UUID,
            customer_id: uuid.UUID,
            shipping_address: Address
    ):
        super().__init__(id)
        self.customer_id = customer_id
        self.shipping_address = shipping_address
        self.status = OrderStatus.PENDING
        self._items: List[OrderItem] = []
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def add_item(self, product: Product, quantity: int) -> None:
        """Добавить товар в заказ"""
        self._validate_can_modify()

        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if not product.is_active:
            raise InvalidOrderOperation("Cannot add inactive product")

        # Обновляем существующий товар или добавляем новый
        existing_item = self._find_item_by_product_id(product.product_id)
        if existing_item:
            existing_item.increase_quantity(quantity)
        else:
            new_item = OrderItem(
                product_id=product.product_id,
                product_name=product.name,
                unit_price=product.price,
                quantity=quantity
            )
            self._items.append(new_item)

        self._update_timestamp()

    def remove_item(self, product_id: ProductId) -> None:
        """Удалить товар из заказа"""
        self._validate_can_modify()
        self._items = [item for item in self._items if item.product_id != product_id]
        self._update_timestamp()

    def update_item_quantity(self, product_id: ProductId, new_quantity: int) -> None:
        """Обновить количество товара в заказе"""
        self._validate_can_modify()

        item = self._find_item_by_product_id(product_id)
        if not item:
            raise ValueError("Item not found in order")

        item.update_quantity(new_quantity)
        self._update_timestamp()

    def confirm(self) -> None:
        """Подтвердить заказ"""
        if self.status != OrderStatus.PENDING:
            raise InvalidOrderOperation("Order already confirmed or cancelled")

        if not self._items:
            raise InvalidOrderOperation("Cannot confirm empty order")

        self.status = OrderStatus.CONFIRMED
        self._update_timestamp()

    def cancel(self) -> None:
        """Отменить заказ"""
        if self.status in [OrderStatus.SHIPPED, OrderStatus.DELIVERED]:
            raise InvalidOrderOperation("Cannot cancel shipped or delivered order")

        self.status = OrderStatus.CANCELLED
        self._update_timestamp()

    def mark_as_paid(self) -> None:
        """Пометить заказ как оплаченный"""
        if self.status != OrderStatus.CONFIRMED:
            raise InvalidOrderOperation("Only confirmed orders can be marked as paid")

        self.status = OrderStatus.PAID
        self._update_timestamp()

    def _find_item_by_product_id(self, product_id: ProductId) -> Optional[OrderItem]:
        """Найти элемент заказа по ID продукта"""
        return next((item for item in self._items if item.product_id == product_id), None)

    def _validate_can_modify(self) -> None:
        """Проверить, можно ли изменять заказ"""
        if self.status != OrderStatus.PENDING:
            raise InvalidOrderOperation("Cannot modify order in current status")

    def _update_timestamp(self) -> None:
        """Обновить временную метку изменения"""
        self.updated_at = datetime.utcnow()

    @property
    def items(self) -> List[OrderItem]:
        """Возвращает копию списка элементов для инкапсуляции"""
        return self._items.copy()

    @property
    def total_amount(self) -> Money:
        """Общая сумма заказа"""
        if not self._items:
            return Money(0)

        total = Money(0)
        for item in self._items:
            total += item.total_price
        return total

    @property
    def item_count(self) -> int:
        """Общее количество товаров в заказе"""
        return sum(item.quantity for item in self._items)

    def __repr__(self):
        return (f"Order(id={self.id}, status={self.status.value}, "
                f"total={self.total_amount}, items={len(self._items)})")