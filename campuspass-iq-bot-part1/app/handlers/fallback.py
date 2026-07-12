from __future__ import annotations

from aiogram import F, Router
from aiogram.types import Message

from app.core.constants import UNKNOWN_TEXT

router = Router(name="fallback")


@router.message(F.chat.type == "private")
async def unknown_message(message: Message) -> None:
    await message.answer(UNKNOWN_TEXT)
