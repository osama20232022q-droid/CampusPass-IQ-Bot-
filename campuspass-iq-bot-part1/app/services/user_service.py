from __future__ import annotations

from aiogram.types import User as TelegramUser
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.base import utc_now
from app.db.models import User


async def upsert_telegram_user(
    session: AsyncSession,
    telegram_user: TelegramUser,
    admin_ids: frozenset[int],
) -> User:
    result = await session.execute(
        select(User).where(User.telegram_id == telegram_user.id).with_for_update()
    )
    user = result.scalar_one_or_none()
    is_admin = telegram_user.id in admin_ids

    if user is None:
        user = User(
            telegram_id=telegram_user.id,
            username=telegram_user.username,
            first_name=telegram_user.first_name,
            last_name=telegram_user.last_name,
            language_code=telegram_user.language_code,
            is_bot=telegram_user.is_bot,
            is_admin=is_admin,
            last_seen_at=utc_now(),
        )
        session.add(user)
    else:
        user.username = telegram_user.username
        user.first_name = telegram_user.first_name
        user.last_name = telegram_user.last_name
        user.language_code = telegram_user.language_code
        user.is_admin = is_admin
        user.last_seen_at = utc_now()

    await session.flush()
    return user
