from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ...infrastructure.database.connection import get_db
from ...infrastructure.repositories.order_repository import PostgreSQLOrderRepository
from ...infrastructure.repositories.product_repository import PostgreSQLProductRepository
from ...domain.services.order_pricing_service import OrderPricingService
from ...application.services.order_application_service import OrderApplicationService

async def get_order_repository(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> PostgreSQLOrderRepository:
    """ dependency для репозитория заказов"""
    return PostgreSQLOrderRepository(db)

async def get_product_repository(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> PostgreSQLProductRepository:
    """ dependency для репозитория продуктов"""
    return PostgreSQLProductRepository(db)

async def get_pricing_service() -> OrderPricingService:
    """ dependency для сервиса pricing"""
    return OrderPricingService()

async def get_order_service(
    order_repo: Annotated[PostgreSQLOrderRepository, Depends(get_order_repository)],
    product_repo: Annotated[PostgreSQLProductRepository, Depends(get_product_repository)],
    pricing_service: Annotated[OrderPricingService, Depends(get_pricing_service)]
) -> OrderApplicationService:
    """ dependency для прикладного сервиса заказов"""
    return OrderApplicationService(order_repo, product_repo, pricing_service)