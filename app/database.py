from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from pydantic_settings import BaseSettings
import os


class Settings(BaseSettings):
    postgres_host: str = os.getenv("POSTGRES_HOST", "localhost")
    postgres_port: int = os.getenv("POSTGRES_PORT", 5432)
    postgres_db: str = os.getenv("POSTGRES_DB", "sds_inventory")
    postgres_user: str = os.getenv("POSTGRES_USER", "postgres")
    postgres_password: str = os.getenv("POSTGRES_PASSWORD", "password")
    environment: str = os.getenv("ENVIRONMENT", "local")
    
    class Config:
        env_file = ".env"

settings = Settings()

# Base database URL (plain postgresql://)
BASE_DATABASE_URL = f"postgresql://{settings.postgres_user}:{settings.postgres_password}@{settings.postgres_host}:{settings.postgres_port}/{settings.postgres_db}"

# For SQLAlchemy async engine (with +asyncpg driver)
ASYNC_DATABASE_URL = f"postgresql+asyncpg://{settings.postgres_user}:{settings.postgres_password}@{settings.postgres_host}:{settings.postgres_port}/{settings.postgres_db}"
async_engine = create_async_engine(ASYNC_DATABASE_URL, echo=True)

# For SQLAlchemy sync engine (with +psycopg2 driver)
SYNC_DATABASE_URL = f"postgresql+psycopg2://{settings.postgres_user}:{settings.postgres_password}@{settings.postgres_host}:{settings.postgres_port}/{settings.postgres_db}"
sync_engine = create_engine(SYNC_DATABASE_URL, echo=True)

# For direct asyncpg connection (plain postgresql://)
ASYNCPG_DATABASE_URL = BASE_DATABASE_URL

# Session makers
AsyncSessionLocal = sessionmaker(
    async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

SyncSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=sync_engine
)

Base = declarative_base()

# Dependency functions
async def get_async_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

def get_sync_db():
    db = SyncSessionLocal()
    try:
        yield db
    finally:
        db.close()

# Direct asyncpg connection for raw queries (using plain postgresql:// URL)
async def get_asyncpg_connection():
    import asyncpg
    conn = await asyncpg.connect(ASYNCPG_DATABASE_URL)  # Uses BASE_DATABASE_URL
    try:
        yield conn
    finally:
        await conn.close()