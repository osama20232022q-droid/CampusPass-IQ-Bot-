from aiogram import Router

from app.handlers import admin, menu, registration, start, support


def build_router() -> Router:
    router = Router(name="root")
    router.include_router(start.router)
    router.include_router(registration.router)
    router.include_router(menu.router)
    router.include_router(support.router)
    router.include_router(admin.router)
    return router
