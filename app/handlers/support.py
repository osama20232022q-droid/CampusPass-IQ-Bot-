from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

from app.core.config import Settings
from app.core.constants import SUPPORT_TEXT
from app.keyboards.inline import support_keyboard

router = Router(name="support")


@router.message(Command("support"), F.chat.type == "private")
async def command_support(message: Message, settings: Settings) -> None:
    keyboard = support_keyboard(settings.support_username)
    extra = "" if keyboard else "\n\nلم يتم ضبط معرف الدعم بعد. عدّل SUPPORT_USERNAME في ملف .env."
    await message.answer(SUPPORT_TEXT + extra, reply_markup=keyboard)
