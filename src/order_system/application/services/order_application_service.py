import uuid
from typing import List
from decimal import Decimal
from ...domain.aggregates.order import Order
from ...domain.entities.product import Product
from ...domain.value_objects.address import Address
from ...domain.value_objects.money import Money
from ...domain.services.order_pricing_service import OrderPricingService
from ...infrastructure.repositories.base import OrderRepository, ProductRepository


class OrderApplicationService:
    """
    Прикладной сервис для операций с заказами.
    Теперь работает с реальными репозиториями БД.
    """

    def __init__(
            self,
            order_repository: OrderRepository,
            product_repository: ProductRepository,
            order_pricing_service: OrderPricingService
    ):
        self.order_repository = order_repository
        self.product_repository = product_repository
        self.pricing_service = order_pricing_service

    async def create_order(self, customer_id: uuid.UUID, shipping_address: Address) -> uuid.UUID:
        """Создать новый заказ"""
        order_id = uuid.uuid4()
        order = Order(order_id, customer_id, shipping_address)

        await self.order_repository.save(order)
        return order_id

    async def add_item_to_order(
            self,
            order_id: uuid.UUID,
            product_id: uuid.UUID,
            quantity: int
    ) -> None:
        """Добавить товар в заказ"""
        # Получаем продукт из репозитория
        product = await self.product_repository.get_by_id(product_id)
        if not product:
            raise ValueError(f"Product with id {product_id} not found")

        order = await self._get_order_or_raise(order_id)
        order.add_item(product, quantity)
        await self.order_repository.save(order)

    async def remove_item_from_order(self, order_id: uuid.UUID, product_id: uuid.UUID) -> None:
        """Удалить товар из заказа"""
        from ...domain.value_objects.product_id import ProductId

        order = await self._get_order_or_raise(order_id)
        order.remove_item(ProductId(product_id))
        await self.order_repository.save(order)

    async def confirm_order(self, order_id: uuid.UUID) -> None:
        """Подтвердить заказ"""
        order = await self._get_order_or_raise(order_id)
        order.confirm()
        await self.order_repository.save(order)

    async def cancel_order(self, order_id: uuid.UUID) -> None:
        """Отменить заказ"""
        order = await self._get_order_or_raise(order_id)
        order.cancel()
        await self.order_repository.save(order)

    async def calculate_order_total_with_discount(
            self,
            order_id: uuid.UUID,
            discount_percentage: float
    ) -> Money:
        """Рассчитать сумму заказа со скидкой"""
        order = await self._get_order_or_raise(order_id)
        return self.pricing_service.calculate_discounted_total(
            order,
            Decimal(str(discount_percentage))
        )

    async def get_customer_orders(self, customer_id: uuid.UUID) -> List[Order]:
        """Получить все заказы клиента"""
        return await self.order_repository.find_by_customer(customer_id)

    async def get_order_details(self, order_id: uuid.UUID) -> Order:
        """Получить детали заказа"""
        return await self._get_order_or_raise(order_id)

    async def _get_order_or_raise(self, order_id: uuid.UUID) -> Order:
        """Вспомогательный метод для получения заказа"""
        order = await self.order_repository.get_by_id(order_id)
        if not order:
            raise ValueError(f"Order with id {order_id} not found")
        return order