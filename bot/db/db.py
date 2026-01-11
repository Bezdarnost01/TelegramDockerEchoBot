from sqlalchemy import MetaData, event
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy_repr import RepresentableBase

from bot.config.settings import settings


db_metadata = MetaData()


class Base(RepresentableBase, DeclarativeBase):
    metadata = db_metadata


db_engine = create_async_engine(settings.DATABASE_URL)
db_sessionmaker = async_sessionmaker(db_engine, expire_on_commit=False)


async def get_session() -> AsyncSession: # type: ignore
    async with db_sessionmaker() as session:
        yield session