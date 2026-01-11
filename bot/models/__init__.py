from bot.db.db import Base, db_engine

from .users import Users
from .users import UsersMessages


async def init_all_databases() -> None:
    """Create all tables for the application models."""

    async with db_engine.begin() as conn:
        await conn.run_sync(Users.metadata.create_all)
        await conn.run_sync(UsersMessages.metadata.create_all)