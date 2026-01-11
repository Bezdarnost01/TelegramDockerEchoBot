from bot.models import Users
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

class UserManager:
    
    @staticmethod
    async def create_user(db: AsyncSession, 
                          telegram_id: int,
                          first_name: str | None = None,
                          second_name: str | None = None) -> Users | None:
        """Создание юзера

        Args:
            db (AsyncSession):
            telegram_id (int):

        Returns:
            Users | None:
        """
        result = await db.execute(select(Users).where(Users.telegram_id == telegram_id))

        if result.scalar_one_or_none():
            return None
        
        new_user = Users(
            telegram_id=telegram_id,
            first_name=first_name,
            second_name=second_name
        )

        db.add(new_user)
        await db.commit()
        return new_user
    
    @staticmethod
    async def get_user(db: AsyncSession, telegram_id: int) -> Users | None:
        result = await db.execute(select(Users).where(Users.telegram_id == telegram_id))

        return result.scalar_one_or_none()