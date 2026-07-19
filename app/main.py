from __future__ import annotations

import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import BotCommand
from pydantic import ValidationError

from app.config import get_settings
from app.db import Database
from app.handlers import build_router
from app.middleware import DependencyMiddleware


async def configure_bot(bot: Bot, settings) -> None:
    await bot.set_my_name(name=settings.bot_name[:64])
    await bot.set_my_short_description(
        short_description=settings.bot_short_description[:120]
    )
    await bot.set_my_description(description=settings.bot_description[:512])
    await bot.set_my_commands(
        [
            BotCommand(command="start", description="بدء واستخدام البوت"),
            BotCommand(command="help", description="المساعدة"),
            BotCommand(command="support", description="التواصل مع الدعم"),
        ]
    )


async def run() -> None:
    try:
        settings = get_settings()
    except ValidationError as error:
        print("CONFIGURATION ERROR", file=sys.stderr)
        print(error, file=sys.stderr)
        raise SystemExit(2) from error

    logging.basicConfig(
        level=getattr(logging, settings.log_level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    logger = logging.getLogger("campuspass")

    database = Database(settings)
    await database.create_tables()

    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dispatcher = Dispatcher(storage=MemoryStorage())
    dependency = DependencyMiddleware(database, settings)
    dispatcher.update.outer_middleware(dependency)
    dispatcher.include_router(build_router())

    await configure_bot(bot, settings)
    await bot.delete_webhook(drop_pending_updates=False)
    logger.info("Bot started in polling mode")

    try:
        await dispatcher.start_polling(bot, allowed_updates=dispatcher.resolve_used_update_types())
    finally:
        await bot.session.close()
        await database.close()


if __name__ == "__main__":
    asyncio.run(run())
