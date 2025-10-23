from fastapi import APIRouter, HTTPException, Depends, status
import uuid
from typing import List
from ....application.services.product_application_service import ProductApplicationService
from ...schemas.product_schemas import (
    ProductCreateRequest,
    ProductResponse,
    ProductUpdateRequest
)
from ...dependencies import get_product_service

router = APIRouter(prefix="/products", tags=["products"])

@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product(
    request: ProductCreateRequest,
    product_service: ProductApplicationService = Depends(get_product_service)
):
    """Создать новый продукт"""
    try:
        product_id = await product_service.create_product(
            name=request.name,
            price=request.price,
            description=request.description,
            sku=request.sku
        )
        product = await product_service.get_product_details(product_id)
        return ProductResponse.model_validate(product)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[ProductResponse])
async def list_products(
    product_service: ProductApplicationService = Depends(get_product_service)
):
    """Получить список всех активных продуктов"""
    products = await product_service.get_active_products()
    return [ProductResponse.model_validate(product) for product in products]

@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: uuid.UUID,
    product_service: ProductApplicationService = Depends(get_product_service)
):
    """Получить информацию о продукте"""
    try:
        product = await product_service.get_product_details(product_id)
        return ProductResponse.model_validate(product)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: uuid.UUID,
    request: ProductUpdateRequest,
    product_service: ProductApplicationService = Depends(get_product_service)
):
    """Обновить информацию о продукте"""
    try:
        await product_service.update_product(
            product_id=product_id,
            name=request.name,
            price=request.price,
            description=request.description
        )
        product = await product_service.get_product_details(product_id)
        return ProductResponse.model_validate(product)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))