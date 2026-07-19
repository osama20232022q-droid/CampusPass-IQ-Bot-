from __future__ import annotations

from aiogram import F, Router
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import Settings
from app.repositories import active_offers, get_user, user_orders
from app.utils import safe

router = Router(name="menu")


@router.message(F.text.func(lambda text: isinstance(text, str) and "معلوماتي" in text))
async def profile_handler(message: Message, session: AsyncSession) -> None:
    if message.from_user is None:
        return
    user = await get_user(session, message.from_user.id)
    if not user:
        await message.answer("استخدم /start أولاً.")
        return
    text = (
        "👤 <b>معلوماتي</b>\n\n"
        f"الاسم: {safe(user.full_name)}\n"
        f"الهاتف: {safe(user.phone)}\n"
        f"المحافظة: {safe(user.governorate)}\n"
        f"الجامعة: {safe(user.university)}\n"
        f"الكلية: {safe(user.college)}\n"
        f"القسم: {safe(user.department)}\n"
        f"المرحلة: {safe(user.stage)}\n"
        f"النقاط: {user.points}"
    )
    await message.answer(text)


@router.message(F.text.func(lambda text: isinstance(text, str) and ("الاشتراكات" in text or "العروض" in text)))
async def offers_handler(message: Message, session: AsyncSession, settings: Settings) -> None:
    offers = await active_offers(session)
    if not offers:
        await message.answer(settings.no_offers_text)
        return
    lines = ["🔥 <b>العروض المتاحة</b>"]
    for offer in offers:
        total = offer.price_iqd + offer.service_fee_iqd
        lines.append(
            f"\n• {safe(offer.title)}\n"
            f"السعر: {offer.price_iqd:,} د.ع\n"
            f"رسوم الخدمة: {offer.service_fee_iqd:,} د.ع\n"
            f"الإجمالي: {total:,} د.ع"
        )
    await message.answer("\n".join(lines))


@router.message(F.text.func(lambda text: isinstance(text, str) and "طلباتي" in text))
async def orders_handler(message: Message, session: AsyncSession) -> None:
    if message.from_user is None:
        return
    user = await get_user(session, message.from_user.id)
    if not user:
        await message.answer("استخدم /start أولاً.")
        return
    orders = await user_orders(session, user.id)
    if not orders:
        await message.answer("لا توجد طلبات حتى الآن.")
        return
    lines = ["📦 <b>طلباتي</b>"]
    for order in orders:
        lines.append(f"\n• {order.public_id} — {order.status} — {order.total_iqd:,} د.ع")
    await message.answer("\n".join(lines))


@router.message(F.text.func(lambda text: isinstance(text, str) and "نقاطي" in text))
async def points_handler(message: Message, session: AsyncSession) -> None:
    if message.from_user is None:
        return
    user = await get_user(session, message.from_user.id)
    points = user.points if user else 0
    await message.answer(f"🎁 رصيد نقاطك الحالي: {points} نقطة")
