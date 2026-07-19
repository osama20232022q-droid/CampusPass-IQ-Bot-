from __future__ import annotations

import logging

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import Settings
from app.keyboards import main_keyboard, terms_keyboard
from app.repositories import get_or_create_user
from app.states import RegistrationStates

router = Router(name="start")
logger = logging.getLogger(__name__)


@router.message(CommandStart())
async def start_handler(
    message: Message,
    state: FSMContext,
    session: AsyncSession,
    settings: Settings,
) -> None:
    await state.clear()
    tg_user = message.from_user
    if tg_user is None:
        return
    user = await get_or_create_user(
        session,
        telegram_id=tg_user.id,
        telegram_username=tg_user.username,
        telegram_name=tg_user.full_name,
    )
    if user.is_registered or not settings.registration_required:
        markup = main_keyboard(settings, is_admin=settings.is_admin(tg_user.id))
        await message.answer(settings.welcome_text, reply_markup=markup)
        return

    text = f"{settings.welcome_text}\n\nقبل التسجيل يجب الموافقة على الشروط والخصوصية."
    if settings.welcome_photo:
        try:
            await message.answer_photo(settings.welcome_photo, caption=text, reply_markup=terms_keyboard())
            return
        except Exception as exc:
            logger.warning("Welcome photo could not be sent: %s", exc)
    await message.answer(text, reply_markup=terms_keyboard())


@router.callback_query(F.data == "terms:view")
async def terms_view(callback: CallbackQuery, settings: Settings) -> None:
    await callback.answer()
    if callback.message:
        await callback.message.answer(
            f"📄 الشروط:\n{settings.terms_text}\n\n🔐 الخصوصية:\n{settings.privacy_text}"
        )


@router.callback_query(F.data == "terms:accept")
async def terms_accept(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()
    await state.set_state(RegistrationStates.full_name)
    if callback.message:
        await callback.message.answer(
            "اكتب اسمك الثلاثي باللغة العربية.\nمثال: علي محمد حسن"
        )


@router.message(Command("cancel"))
async def cancel_handler(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer("تم إلغاء العملية. استخدم /start للعودة.")
