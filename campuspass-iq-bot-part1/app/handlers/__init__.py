from __future__ import annotations

from aiogram import Router

from app.handlers import admin, fallback, help, menu, start, support


def build_root_router() -> Router:
    router = Router(name="root")
    router.include_routers(
        start.router,
        help.router,
        support.router,
        admin.router,
        menu.router,
        fallback.router,
    )
    return router
