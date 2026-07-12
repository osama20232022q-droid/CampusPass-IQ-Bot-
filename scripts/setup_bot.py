from __future__ import annotations

import asyncio

from app.bot import build_bot
from app.core.config import get_settings
from app.services.bot_profile import configure_bot_profile


async def main() -> None:
    settings = get_settings()
    bot = build_bot(settings)
    try:
        await configure_bot_profile(bot, settings)
        print("Bot commands, name, description, and about text were configured.")
        print("Upload the profile photo manually with @BotFather /setuserpic.")
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
