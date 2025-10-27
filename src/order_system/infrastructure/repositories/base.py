from abc import ABC, abstractmethod
from typing import Optional, List
import uuid
from ...domain.aggregates.order import Order
from ...domain.entities.product import Product
from ...domain.entities.user import User


class UserRepository(ABC):
    """Интерфейс репозитория пользователей"""

    @abstractmethod
    async def get_by_id(self, user_id: uuid.UUID) -> Optional[User]:
        pass

    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        pass

    @abstractmethod
    async def get_by_username(self, username: str) -> Optional[User]:
        pass

    @abstractmethod
    async def save(self, user: User) -> None:
        pass


class OrderRepository(ABC):
    """Интерфейс репозитория заказов"""

    @abstractmethod
    async def get_by_id(self, order_id: uuid.UUID) -> Optional[Order]:
        pass

    @abstractmethod
    async def save(self, order: Order) -> None:
        pass

    @abstractmethod
    async def find_by_customer(self, customer_id: uuid.UUID) -> List[Order]:
        pass

    @abstractmethod
    async def find_pending_orders(self) -> List[Order]:
        pass

    @abstractmethod
    async def delete(self, order_id: uuid.UUID) -> bool:
        pass


class ProductRepository(ABC):
    """Интерфейс репозитория продуктов"""

    @abstractmethod
    async def get_by_id(self, product_id: uuid.UUID) -> Optional[Product]:
        pass

    @abstractmethod
    async def save(self, product: Product) -> None:
        pass

    @abstractmethod
    async def find_active_products(self) -> List[Product]:
        pass

    @abstractmethod
    async def find_by_sku(self, sku: str) -> Optional[Product]:
        pass

    @abstractmethod
    async def delete(self, product_id: uuid.UUID) -> bool:
        pass