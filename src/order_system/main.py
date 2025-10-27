import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .infrastructure.database.connection import db_connection
from .interfaces.api.endpoints.orders import router as orders_router
from .interfaces.api.endpoints.products import router as products_router
from .interfaces.api.endpoints.auth import router as auth_router


def create_application() -> FastAPI:
    app = FastAPI(
        title="DDD Order System with Authentication",
        description="Domain Driven Design Order Management System with JWT Authentication",
        version="2.0.0"
    )

    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000"],  # React app
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Подключаем роутеры
    app.include_router(auth_router, prefix="/api/v1")
    app.include_router(orders_router, prefix="/api/v1")
    app.include_router(products_router, prefix="/api/v1")

    @app.on_event("startup")
    async def startup_event():
        await db_connection.init_models()
        print("Database models initialized")

    @app.get("/")
    async def root():
        return {"message": "DDD Order System with Authentication is running"}

    @app.get("/health")
    async def health_check():
        return {"status": "healthy", "authentication": "JWT"}

    return app


app = create_application()

if __name__ == "__main__":
    uvicorn.run("order_system.main:app", host="0.0.0.0", port=8000, reload=True)