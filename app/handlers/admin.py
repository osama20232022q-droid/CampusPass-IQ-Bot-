from __future__ import annotations

from aiogram import F, Router
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import Settings
from app.repositories import dashboard_counts

router = Router(name="admin")


@router.message(F.text.func(lambda text: isinstance(text, str) and "لوحة الإدارة" in text))
async def admin_dashboard(
    message: Message,
    session: AsyncSession,
    settings: Settings,
) -> None:
    if message.from_user is None or not settings.is_admin(message.from_user.id):
        await message.answer("غير مصرح لك.")
        return
    counts = await dashboard_counts(session)
    text = (
        "🛡 <b>لوحة الإدارة — الهيكل الأساسي</b>\n\n"
        f"المستخدمون: {counts['users']}\n"
        f"المسجلون: {counts['registered']}\n"
        f"العروض النشطة: {counts['offers']}\n"
        f"الطلبات: {counts['orders']}\n"
        f"تذاكر الدعم: {counts['tickets']}\n\n"
        "الأجزاء القادمة ستضيف إدارة المنصات والعروض والدفع والأكواد والتقارير."
    )
    await message.answer(text)
