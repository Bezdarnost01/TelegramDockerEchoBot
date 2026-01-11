from aiogram import BaseMiddleware
from bot.db.db import db_sessionmaker

class DBSessionMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        async with db_sessionmaker() as session:
            data["db"] = session
            return await handler(event, data)
