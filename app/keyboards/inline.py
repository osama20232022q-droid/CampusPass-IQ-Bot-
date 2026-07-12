from __future__ import annotations

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def support_keyboard(username: str) -> InlineKeyboardMarkup | None:
    if not username:
        return None

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💬 فتح محادثة الدعم",
                    url=f"https://t.me/{username}",
                )
            ]
        ]
    )
