from typing import Optional
from .base import DomainEntity
from ..value_objects.money import Money
from ..value_objects.product_id import ProductId


class Product(DomainEntity):
    """
    Сущность Product - товар в каталоге.
    Имеет идентификатор и может изменять состояние.
    """

    def __init__(
            self,
            id: ProductId,
            name: str,
            price: Money,
            description: str = "",
            sku: Optional[str] = None
    ):
        super().__init__(id.value)
        self._product_id = id
        self.name = name
        self.price = price
        self.description = description
        self.sku = sku
        self._is_active = True

    @property
    def product_id(self) -> ProductId:
        return self._product_id

    def deactivate(self) -> None:
        """Деактивировать продукт"""
        self._is_active = False

    def activate(self) -> None:
        """Активировать продукт"""
        self._is_active = True

    @property
    def is_active(self) -> bool:
        return self._is_active

    def change_price(self, new_price: Money) -> None:
        """Изменить цену продукта"""
        self.price = new_price

    def update_description(self, new_description: str) -> None:
        """Обновить описание продукта"""
        self.description = new_description

    def __repr__(self):
        return f"Product(id={self.product_id}, name='{self.name}', price={self.price})"