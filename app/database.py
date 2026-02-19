from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

# Параметры подключения к БД в Docker
SQLALCHEMY_DATABASE_URL = "postgresql+asyncpg://user:password@db_tasks:5432/tasks_db"

engine = create_async_engine(SQLALCHEMY_DATABASE_URL, echo=True)

AsyncSessionLocal = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

Base = declarative_base()

# Главная функция для получения сессии базы данных
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session