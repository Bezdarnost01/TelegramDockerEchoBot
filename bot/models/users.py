from sqlalchemy import BigInteger, Integer, Boolean, String, func, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from bot.db.db import Base


class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    telegram_id: Mapped[int] = mapped_column(
        BigInteger, unique=True, index=True, nullable=False
    )

    first_name: Mapped[str] = mapped_column(
        String, nullable=True
    )

    second_name: Mapped[str] = mapped_column(
        String, nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

class UsersMessages(Base):
    __tablename__ = "users_messages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    telegram_id: Mapped[int] = mapped_column(
        BigInteger, index=True, nullable=False
    )

    message_text: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    message_id: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )