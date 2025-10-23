import uvicorn
from fastapi import FastAPI
from .infrastructure.database.connection import db_connection
from .interfaces.api.endpoints.orders import router as orders_router
from .interfaces.api.endpoints.products import router as products_router


def create_application() -> FastAPI:
    """Фабрика для создания приложения FastAPI"""
    app = FastAPI(
        title="DDD Order System with PostgreSQL",
        description="Domain Driven Design Order Management System with Real Database",
        version="1.0.0"
    )

    # Подключаем роутеры
    app.include_router(orders_router)
    app.include_router(products_router)

    @app.on_event("startup")
    async def startup_event():
        """Инициализация при запуске"""
        await db_connection.init_models()
        print("Database models initialized")

    @app.get("/")
    async def root():
        return {"message": "DDD Order System with PostgreSQL is running"}

    @app.get("/health")
    async def health_check():
        return {"status": "healthy", "database": "PostgreSQL"}

    return app


app = create_application()

if __name__ == "__main__":
    uvicorn.run("order_system.main:app", host="0.0.0.0", port=8000, reload=True)