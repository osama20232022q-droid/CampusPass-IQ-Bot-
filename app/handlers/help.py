from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

from app.core.constants import HELP_TEXT

router = Router(name="help")


@router.message(Command("help"), F.chat.type == "private")
async def command_help(message: Message) -> None:
    await message.answer(HELP_TEXT)
