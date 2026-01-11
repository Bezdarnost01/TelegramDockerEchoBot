import sys
import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from sqlalchemy.ext.asyncio import AsyncSession

from bot.config.settings import settings
from bot.crud.users import UserManager
from bot.crud.messages import MessageManager
from bot.models import init_all_databases
from bot.middlewares.db_middleware import DBSessionMiddleware

dp = Dispatcher()
logger = logging.getLogger(__name__)

@dp.message(CommandStart())
async def start_command(msg: Message, db: AsyncSession) -> None:
    user = msg.from_user

    db_user = await UserManager.get_user(
        db=db,
        telegram_id=user.id,
    )

    if not db_user:
        db_user = await UserManager.create_user(
            db=db,
            telegram_id=user.id,
            first_name=user.first_name,
            second_name=user.last_name,
        )

    await msg.answer(f"Привет, {db_user.first_name}")

@dp.message()
async def message_handler(msg: Message, db: AsyncSession) -> None:
    user = msg.from_user

    db_user_message = await MessageManager.get_user_message(
        db=db,
        message_id=msg.message_id,
    )

    if not db_user_message:
        db_user_message = await MessageManager.create_message_user(
            db=db,
            telegram_id=user.id,
            message_id=msg.message_id,
            message_text=msg.text,
        )

    user_messages_count = await MessageManager.get_messages_count(db=db, telegram_id=user.id)
    await msg.answer(f"Какое интересное сообщение с текстом: {db_user_message.message_text}\n\nЭто твоё {user_messages_count} по счёту бесполезное сообщение!")

async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    session = AiohttpSession(timeout=60)
    bot = Bot(
        token=settings.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
        session=session,
    )

    await init_all_databases()
    dp.update.middleware(DBSessionMiddleware())
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception:
        logger.exception("Unhandled exception")
