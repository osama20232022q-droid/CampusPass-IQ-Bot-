from __future__ import annotations

from aiogram import F, Router
from aiogram.types import Message

from app.core.config import Settings
from app.core.constants import ACCESS_DENIED_TEXT, Buttons

router = Router(name="admin")


@router.message(F.text == Buttons.ADMIN)
async def admin_panel_stub(message: Message, settings: Settings) -> None:
    if message.from_user is None or message.from_user.id not in settings.admin_ids:
        await message.answer(ACCESS_DENIED_TEXT)
        return

    await message.answer(
        "<b>لوحة الإدارة — الهيكل الأساسي</b>\n\n"
        "تم التحقق من صلاحية المالك داخل السيرفر. سنبني أقسام الإدارة بالتدريج في الأجزاء القادمة."
    )
