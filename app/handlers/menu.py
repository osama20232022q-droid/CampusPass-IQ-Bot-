from __future__ import annotations

from aiogram import F, Router
from aiogram.types import Message

from app.core.constants import COMING_SOON_TEXT, Buttons

router = Router(name="menu")


@router.message(
    F.text.in_(
        {
            Buttons.PROFILE,
            Buttons.SERVICES,
            Buttons.ORDERS,
            Buttons.OFFERS,
            Buttons.POINTS,
            Buttons.REQUEST_SERVICE,
        }
    )
)
async def menu_placeholder(message: Message) -> None:
    await message.answer(COMING_SOON_TEXT)
