from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

from .config import Config


class Base(DeclarativeBase):
    pass


engine = create_async_engine(Config.DATABASE_URL, echo=True, future=True)
async_session_maker = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


async def create_db_and_tables():
    async with engine.begin() as conn:
        from .tables.users import User

        await conn.run_sync(Base.metadata.create_all)

async def create_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_sessionmaker as session:
        yield session
