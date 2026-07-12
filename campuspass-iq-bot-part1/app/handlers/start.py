from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import Settings
from app.core.constants import WELCOME_TEXT
from app.keyboards.reply import main_menu_keyboard
from app.services.user_service import upsert_telegram_user

router = Router(name="start")


@router.message(CommandStart(), F.chat.type == "private")
async def command_start(message: Message, session: AsyncSession, settings: Settings) -> None:
    if message.from_user is None:
        return

    user = await upsert_telegram_user(session, message.from_user, settings.admin_ids)
    keyboard = main_menu_keyboard(is_admin=user.is_admin)

    if settings.welcome_photo_file_id:
        await message.answer_photo(
            photo=settings.welcome_photo_file_id,
            caption=WELCOME_TEXT,
            reply_markup=keyboard,
        )
    else:
        await message.answer(WELCOME_TEXT, reply_markup=keyboard)
