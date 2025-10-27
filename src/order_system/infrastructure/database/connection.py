import os
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from dotenv import load_dotenv
from ...infrastructure.database import Base

load_dotenv()


class DatabaseConnection:
    """Управление подключением к PostgreSQL"""

    def __init__(self):
        self.database_url = os.getenv(
            "DATABASE_URL",
            "postgresql+asyncpg://postgres:password@localhost:5432/order_system"
        )
        self.engine = create_async_engine(
            self.database_url,
            echo=True,  # Логирование SQL запросов
            future=True
        )
        self.session_factory = async_sessionmaker(
            self.engine,
            class_=AsyncSession,
            expire_on_commit=False
        )

    async def init_models(self):
        """Инициализация таблиц в БД"""
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    async def get_session(self) -> AsyncSession:
        """Получить сессию БД"""
        async with self.session_factory() as session:
            try:
                yield session
            finally:
                await session.close()


# Глобальный экземпляр подключения
db_connection = DatabaseConnection()


# Dependency для FastAPI
async def get_db():
    async for session in db_connection.get_session():
        yield session