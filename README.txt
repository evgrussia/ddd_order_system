
Cистема управления заказами в интернет-магазине

Реализована с применением Domain Driven Design

ddd_order_system/
├── pyproject.toml
├── requirements.txt
└── src/
    └── order_system/
        ├── __init__.py
        ├── domain/                       # Доменный слой
        │   ├── __init__.py
        │   ├── exceptions.py
        │   ├── value_objects/
        │   │   ├── __init__.py
        │   │   ├── money.py
        │   │   ├── address.py
        │   │   └── product_id.py
        │   ├── entities/
        │   │   ├── __init__.py
        │   │   ├── base.py
        │   │   ├── product.py
        │   │   └── order_item.py
        │   ├── aggregates/
        │   │   ├── __init__.py
        │   │   └── order.py
        │   └── services/
        │       ├── __init__.py
        │       └── order_pricing_service.py
        ├── application/                  # Прикладной слой
        │   ├── __init__.py
        │   └── services/
        │       ├── __init__.py
        │       └── order_application_service.py
        ├── infrastructure/               # Инфраструктурный слой
        │   ├── __init__.py
        │   ├── database/
        │   │   ├── __init__.py
        │   │   ├── connection.py
        │   │   ├── models.py
        │   │   └── migrations/
        │   └── repositories/
        │       ├── __init__.py
        │       ├── base.py
        │       ├── order_repository.py
        │       └── product_repository.py
        ├── interfaces/                   # Интерфейсный слой
        │   ├── __init__.py
        │   └── api/
        │       ├── __init__.py
        │       ├── dependencies.py
        │       ├── endpoints/
        │       │   ├── __init__.py
        │       │   └── orders.py
        │       │   └── products.py
        │       └── schemas/
        │           ├── __init__.py
        │           └── order_schemas.py
        └── main.py                       # Точка входа


Ключевые принципы DDD в этом примере:

Единый язык (Ubiquitous Language) - используем термины из доменной области: Order, Product, Money, Address

Изоляция домена - бизнес-логика содержится в доменном слое, без зависимостей от внешних фреймворков

Агрегаты - Order является корнем агрегата, управляющим своими OrderItem

Value Objects - Money, Address, ProductId иммутабельны и не имеют идентификатора

Инварианты - Order проверяет бизнес-правила (нельзя изменить подтвержденный заказ и т.д.)

Слоистая архитектура - четкое разделение на доменный, прикладной и инфраструктурный слои

Этот пример демонстрирует основные концепции DDD и может быть расширен для реального применения.



Запуск приложения

bash
# Запуск PostgreSQL
docker-compose up -d

# Установка зависимостей
pip install -r requirements.txt

# Запуск приложения
cd src
uvicorn order_system.main:app --reload --host 0.0.0.0 --port 8000



Примеры CRUD операций через API

bash
# Создание продукта
curl -X POST "http://localhost:8000/products/" \
-H "Content-Type: application/json" \
-d '{
  "name": "Python Programming Book",
  "price": 49.99,
  "description": "Learn Python programming",
  "sku": "BOOK-PYTHON-001"
}'

# Создание заказа
curl -X POST "http://localhost:8000/orders/" \
-H "Content-Type: application/json" \
-d '{
  "customer_id": "550e8400-e29b-41d4-a716-446655440000",
  "street": "123 Main St",
  "city": "New York",
  "postal_code": "10001",
  "country": "USA"
}'

# Добавление товара в заказ
curl -X POST "http://localhost:8000/orders/{order_id}/items" \
-H "Content-Type: application/json" \
-d '{
  "product_id": "product-uuid-here",
  "quantity": 2
}'

# Регистрация пользователя
curl -X POST "http://localhost:8000/api/v1/auth/register" \
-H "Content-Type: application/json" \
-d '{
  "email": "user@example.com",
  "username": "john_doe",
  "password": "securepassword123",
  "first_name": "John",
  "last_name": "Doe"
}'

# Логин и получение токена
curl -X POST "http://localhost:8000/api/v1/auth/login" \
-H "Content-Type: application/x-www-form-urlencoded" \
-d "username=john_doe&password=securepassword123"

# Создание заказа с токеном
curl -X POST "http://localhost:8000/api/v1/orders/" \
-H "Content-Type: application/json" \
-H "Authorization: Bearer YOUR_JWT_TOKEN" \
-d '{
  "street": "123 Main St",
  "city": "New York",
  "postal_code": "10001",
  "country": "USA"
}'

# Получение профиля
curl -X GET "http://localhost:8000/api/v1/auth/me" \
-H "Authorization: Bearer YOUR_JWT_TOKEN"