from __future__ import annotations

from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from app.core.constants import Buttons


def main_menu_keyboard(*, is_admin: bool = False) -> ReplyKeyboardMarkup:
    rows = [
        [KeyboardButton(text=Buttons.SERVICES), KeyboardButton(text=Buttons.PROFILE)],
        [KeyboardButton(text=Buttons.OFFERS), KeyboardButton(text=Buttons.ORDERS)],
        [KeyboardButton(text=Buttons.POINTS), KeyboardButton(text=Buttons.REQUEST_SERVICE)],
    ]
    if is_admin:
        rows.append([KeyboardButton(text=Buttons.ADMIN)])

    return ReplyKeyboardMarkup(
        keyboard=rows,
        resize_keyboard=True,
        is_persistent=True,
        input_field_placeholder="اختر أحد أقسام CampusPass IQ",
    )
