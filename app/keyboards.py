from __future__ import annotations

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from app.config import Settings


def main_keyboard(settings: Settings, *, is_admin: bool) -> object:
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(text=settings.btn_services),
        KeyboardButton(text=settings.btn_profile),
    )
    builder.row(
        KeyboardButton(text=settings.btn_offers),
        KeyboardButton(text=settings.btn_orders),
    )
    builder.row(
        KeyboardButton(text=settings.btn_points),
        KeyboardButton(text=settings.btn_help),
    )
    if is_admin:
        builder.row(KeyboardButton(text=settings.btn_admin))
    return builder.as_markup(resize_keyboard=True, is_persistent=True)


def terms_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ أوافق وأبدأ التسجيل", callback_data="terms:accept")],
            [InlineKeyboardButton(text="📄 الشروط والخصوصية", callback_data="terms:view")],
        ]
    )


def support_contact_keyboard(username: str) -> InlineKeyboardMarkup | None:
    if not username:
        return None
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📨 التواصل مع الدعم", url=f"https://t.me/{username}")]
        ]
    )
