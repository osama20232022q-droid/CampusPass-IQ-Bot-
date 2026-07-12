from __future__ import annotations

import asyncio
import logging

from aiogram import Bot

from app.bot import build_bot, build_dispatcher
from app.core.config import get_settings
from app.core.logging import setup_logging
from app.db.session import build_engine, build_session_factory, create_tables_for_local_development
from app.services.bot_profile import configure_bot_profile

logger = logging.getLogger(__name__)


async def run() -> None:
    settings = get_settings()
    setup_logging(settings.log_level)

    engine = build_engine(settings)
    session_factory = build_session_factory(engine)
    await create_tables_for_local_development(engine, settings)

    bot: Bot = build_bot(settings)
    dispatcher = build_dispatcher(settings, session_factory)

    try:
        await configure_bot_profile(bot, settings)
        await bot.delete_webhook(drop_pending_updates=False)
        me = await bot.get_me()
        logger.info("Starting @%s in %s mode", me.username, settings.environment)
        await dispatcher.start_polling(bot, allowed_updates=dispatcher.resolve_used_update_types())
    finally:
        await dispatcher.storage.close()
        await bot.session.close()
        await engine.dispose()
        logger.info("Bot stopped cleanly")


def main() -> None:
    try:
        asyncio.run(run())
    except (KeyboardInterrupt, SystemExit):
        pass


if __name__ == "__main__":
    main()
