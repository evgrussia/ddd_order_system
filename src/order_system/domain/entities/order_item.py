import uuid
from .base import DomainEntity
from ..value_objects.product_id import ProductId
from ..value_objects.money import Money


class OrderItem(DomainEntity):
    """
    Сущность OrderItem - элемент заказа.
    Существует только в контексте агрегата Order.
    """

    def __init__(
            self,
            product_id: ProductId,
            product_name: str,
            unit_price: Money,
            quantity: int
    ):
        super().__init__()
        self.product_id = product_id
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity

    def update_quantity(self, new_quantity: int) -> None:
        """Обновить количество товара"""
        if new_quantity <= 0:
            raise ValueError("Quantity must be positive")
        self.quantity = new_quantity

    def increase_quantity(self, amount: int = 1) -> None:
        """Увеличить количество товара"""
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.quantity += amount

    def decrease_quantity(self, amount: int = 1) -> None:
        """Уменьшить количество товара"""
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if self.quantity - amount <= 0:
            raise ValueError("Quantity cannot become zero or negative")
        self.quantity -= amount

    @property
    def total_price(self) -> Money:
        return self.unit_price * self.quantity

    def __repr__(self):
        return (f"OrderItem(product_id={self.product_id}, "
                f"product_name='{self.product_name}', "
                f"quantity={self.quantity})")