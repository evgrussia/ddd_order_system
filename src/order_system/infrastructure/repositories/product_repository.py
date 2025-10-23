from typing import Optional, List
import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from ...domain.entities.product import Product
from ...domain.value_objects.money import Money
from ...domain.value_objects.product_id import ProductId
from ..database.models import ProductModel
from .base import ProductRepository


class PostgreSQLProductRepository(ProductRepository):
    """Реализация репозитория продуктов с PostgreSQL"""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, product_id: uuid.UUID) -> Optional[Product]:
        """Получить продукт по ID"""
        stmt = select(ProductModel).where(ProductModel.id == product_id)
        result = await self.session.execute(stmt)
        product_model = result.scalar_one_or_none()

        if not product_model:
            return None

        return self._to_domain_entity(product_model)

    async def save(self, product: Product) -> None:
        """Сохранить продукт (create или update)"""
        stmt = select(ProductModel).where(ProductModel.id == product.id)
        result = await self.session.execute(stmt)
        existing_product = result.scalar_one_or_none()

        if existing_product:
            # Update existing product
            await self._update_product(existing_product, product)
        else:
            # Create new product
            await self._create_product(product)

    async def find_active_products(self) -> List[Product]:
        """Найти все активные продукты"""
        stmt = select(ProductModel).where(ProductModel.is_active == 1)
        result = await self.session.execute(stmt)
        product_models = result.scalars().all()

        return [self._to_domain_entity(model) for model in product_models]

    async def find_by_sku(self, sku: str) -> Optional[Product]:
        """Найти продукт по SKU"""
        stmt = select(ProductModel).where(ProductModel.sku == sku)
        result = await self.session.execute(stmt)
        product_model = result.scalar_one_or_none()

        if not product_model:
            return None

        return self._to_domain_entity(product_model)

    async def delete(self, product_id: uuid.UUID) -> bool:
        """Удалить продукт (soft delete)"""
        stmt = select(ProductModel).where(ProductModel.id == product_id)
        result = await self.session.execute(stmt)
        product_model = result.scalar_one_or_none()

        if product_model:
            product_model.is_active = 0
            return True
        return False

    async def _create_product(self, product: Product) -> None:
        """Создать новый продукт в БД"""
        product_model = ProductModel(
            id=product.id,
            name=product.name,
            description=product.description,
            price=float(product.price.amount),
            currency=product.price.currency,
            sku=product.sku,
            is_active=1 if product.is_active else 0
        )

        self.session.add(product_model)
        await self.session.flush()

    async def _update_product(self, product_model: ProductModel, product: Product) -> None:
        """Обновить существующий продукт в БД"""
        product_model.name = product.name
        product_model.description = product.description
        product_model.price = float(product.price.amount)
        product_model.currency = product.price.currency
        product_model.sku = product.sku
        product_model.is_active = 1 if product.is_active else 0

    def _to_domain_entity(self, product_model: ProductModel) -> Product:
        """Преобразовать модель БД в доменную сущность"""
        money = Money(product_model.price, product_model.currency)

        product = Product(
            id=ProductId(product_model.id),
            name=product_model.name,
            price=money,
            description=product_model.description or "",
            sku=product_model.sku
        )

        if not product_model.is_active:
            product.deactivate()

        return product