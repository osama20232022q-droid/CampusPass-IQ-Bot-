from __future__ import annotations

import logging

from aiogram import F, Bot, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import Settings
from app.keyboards import support_contact_keyboard
from app.repositories import create_ticket, get_user
from app.states import SupportStates

router = Router(name="support")
logger = logging.getLogger(__name__)


@router.message(Command("help"))
async def help_command(message: Message, settings: Settings) -> None:
    await message.answer(settings.help_text)


@router.message(Command("support"))
@router.message(F.text.func(lambda text: isinstance(text, str) and "المساعدة" in text))
async def support_start(message: Message, state: FSMContext, settings: Settings) -> None:
    await state.set_state(SupportStates.waiting_message)
    await message.answer(
        settings.support_text,
        reply_markup=support_contact_keyboard(settings.support_username),
    )


@router.message(SupportStates.waiting_message)
async def support_message(
    message: Message,
    state: FSMContext,
    session: AsyncSession,
    settings: Settings,
    bot: Bot,
) -> None:
    if message.from_user is None:
        return
    text = (message.text or message.caption or "").strip()
    if len(text) < 5:
        await message.answer("اكتب المشكلة بتفصيل أوضح.")
        return
    user = await get_user(session, message.from_user.id)
    if not user:
        await message.answer("استخدم /start أولاً.")
        return
    ticket = await create_ticket(session, user.id, text)
    await state.clear()
    await message.answer(f"تم إنشاء تذكرة الدعم رقم #{ticket.id} ✅")
    admin_text = (
        f"🎫 تذكرة دعم جديدة #{ticket.id}\n"
        f"المستخدم: {message.from_user.full_name}\n"
        f"Telegram ID: {message.from_user.id}\n\n"
        f"{text}"
    )
    for admin_id in settings.admin_ids:
        try:
            await bot.send_message(admin_id, admin_text)
        except Exception as exc:
            logger.warning("Could not notify admin %s: %s", admin_id, exc)
