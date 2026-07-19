from __future__ import annotations

from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import Settings
from app.keyboards import main_keyboard
from app.repositories import save_registration
from app.states import RegistrationStates
from app.utils import normalize_phone, validate_full_name

router = Router(name="registration")


@router.message(RegistrationStates.full_name)
async def register_name(message: Message, state: FSMContext) -> None:
    name = validate_full_name(message.text or "")
    if not name:
        await message.answer("الاسم غير صحيح. اكتب اسمًا ثلاثيًا عربيًا حقيقيًا بدون أرقام أو رموز.")
        return
    await state.update_data(full_name=name)
    await state.set_state(RegistrationStates.phone)
    await message.answer(
        "اكتب رقم هاتفك كتابيًا.\nمثال: 07701234567\nلن يطلب البوت مشاركة جهة الاتصال."
    )


@router.message(RegistrationStates.phone)
async def register_phone(message: Message, state: FSMContext) -> None:
    phone = normalize_phone(message.text or "")
    if not phone:
        await message.answer("رقم غير صحيح. اكتب رقمًا عراقيًا مثل 07701234567.")
        return
    await state.update_data(phone=phone)
    await state.set_state(RegistrationStates.governorate)
    await message.answer("اكتب اسم محافظتك:")


@router.message(RegistrationStates.governorate)
async def register_governorate(message: Message, state: FSMContext) -> None:
    value = (message.text or "").strip()
    if len(value) < 2:
        await message.answer("اكتب اسم المحافظة بصورة صحيحة.")
        return
    await state.update_data(governorate=value)
    await state.set_state(RegistrationStates.university)
    await message.answer("اكتب اسم الجامعة أو المعهد:")


@router.message(RegistrationStates.university)
async def register_university(message: Message, state: FSMContext) -> None:
    value = (message.text or "").strip()
    if len(value) < 2:
        await message.answer("اكتب اسم الجامعة أو المعهد بصورة صحيحة.")
        return
    await state.update_data(university=value)
    await state.set_state(RegistrationStates.college)
    await message.answer("اكتب اسم الكلية:")


@router.message(RegistrationStates.college)
async def register_college(message: Message, state: FSMContext) -> None:
    value = (message.text or "").strip()
    if len(value) < 2:
        await message.answer("اكتب اسم الكلية بصورة صحيحة.")
        return
    await state.update_data(college=value)
    await state.set_state(RegistrationStates.department)
    await message.answer("اكتب اسم القسم:")


@router.message(RegistrationStates.department)
async def register_department(message: Message, state: FSMContext) -> None:
    value = (message.text or "").strip()
    if len(value) < 2:
        await message.answer("اكتب اسم القسم بصورة صحيحة.")
        return
    await state.update_data(department=value)
    await state.set_state(RegistrationStates.stage)
    await message.answer("اكتب المرحلة الدراسية، مثال: الثانية:")


@router.message(RegistrationStates.stage)
async def register_stage(
    message: Message,
    state: FSMContext,
    session: AsyncSession,
    settings: Settings,
) -> None:
    value = (message.text or "").strip()
    if len(value) < 2:
        await message.answer("اكتب المرحلة الدراسية بصورة صحيحة.")
        return
    await state.update_data(stage=value)
    data = await state.get_data()
    if message.from_user is None:
        return
    await save_registration(
        session,
        telegram_id=message.from_user.id,
        data=data,
    )
    await state.clear()
    await message.answer(
        "تم تسجيل معلوماتك بنجاح ✅",
        reply_markup=main_keyboard(
            settings,
            is_admin=settings.is_admin(message.from_user.id),
        ),
    )
