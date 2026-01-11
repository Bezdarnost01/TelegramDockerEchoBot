from bot.models import UsersMessages
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

class MessageManager:
    
    @staticmethod
    async def create_message_user(db: AsyncSession, 
                          telegram_id: int,
                          message_id: int,
                          message_text: str | None = None) -> UsersMessages | None:
        """Создание записи о сообщении юзера

        Args:
            db (AsyncSession):
            message_id (int):
            message_text (str):

        Returns:
            UsersMessages | None:
        """
        result = await db.execute(select(UsersMessages).where(UsersMessages.message_id == message_id))

        if result.scalar_one_or_none():
            return None
        
        new_user_message = UsersMessages(
            telegram_id=telegram_id,
            message_id=message_id,
            message_text=message_text
        )

        db.add(new_user_message)
        await db.commit()
        return new_user_message
    
    @staticmethod
    async def get_user_message(db: AsyncSession, message_id: int) -> UsersMessages | None:
        result = await db.execute(select(UsersMessages).where(UsersMessages.message_id == message_id))

        return result.scalar_one_or_none()
    
    @staticmethod
    async def get_messages_count(db: AsyncSession, telegram_id: int) -> int:
        result = await db.execute(func.count(UsersMessages.telegram_id == telegram_id))

        return result.scalar()