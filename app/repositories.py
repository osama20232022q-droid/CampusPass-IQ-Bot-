from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Offer, Order, SupportTicket, User


async def get_or_create_user(
    session: AsyncSession,
    *,
    telegram_id: int,
    telegram_username: str | None,
    telegram_name: str,
) -> User:
    result = await session.execute(select(User).where(User.telegram_id == telegram_id))
    user = result.scalar_one_or_none()
    if user is None:
        user = User(
            telegram_id=telegram_id,
            telegram_username=telegram_username,
            telegram_name=telegram_name,
        )
        session.add(user)
    else:
        user.telegram_username = telegram_username
        user.telegram_name = telegram_name
    await session.commit()
    await session.refresh(user)
    return user


async def get_user(session: AsyncSession, telegram_id: int) -> User | None:
    result = await session.execute(select(User).where(User.telegram_id == telegram_id))
    return result.scalar_one_or_none()


async def save_registration(
    session: AsyncSession,
    *,
    telegram_id: int,
    data: dict[str, str],
) -> User:
    user = await get_user(session, telegram_id)
    if user is None:
        raise RuntimeError("User does not exist")
    for key in ("full_name", "phone", "governorate", "university", "college", "department", "stage"):
        setattr(user, key, data[key])
    user.is_registered = True
    await session.commit()
    await session.refresh(user)
    return user


async def create_ticket(session: AsyncSession, user_id: int, message: str) -> SupportTicket:
    ticket = SupportTicket(user_id=user_id, message=message)
    session.add(ticket)
    await session.commit()
    await session.refresh(ticket)
    return ticket


async def active_offers(session: AsyncSession) -> list[Offer]:
    result = await session.execute(
        select(Offer).where(Offer.is_active.is_(True)).order_by(Offer.created_at.desc()).limit(20)
    )
    return list(result.scalars().all())


async def user_orders(session: AsyncSession, user_id: int) -> list[Order]:
    result = await session.execute(
        select(Order).where(Order.user_id == user_id).order_by(Order.created_at.desc()).limit(20)
    )
    return list(result.scalars().all())


async def dashboard_counts(session: AsyncSession) -> dict[str, int]:
    users = await session.scalar(select(func.count(User.id))) or 0
    registered = await session.scalar(select(func.count(User.id)).where(User.is_registered.is_(True))) or 0
    offers = await session.scalar(select(func.count(Offer.id)).where(Offer.is_active.is_(True))) or 0
    orders = await session.scalar(select(func.count(Order.id))) or 0
    tickets = await session.scalar(select(func.count(SupportTicket.id))) or 0
    return {
        "users": users,
        "registered": registered,
        "offers": offers,
        "orders": orders,
        "tickets": tickets,
    }
