from __future__ import annotations

import logging

from aiogram import Bot
from aiogram.types import BotCommand, BotCommandScopeAllPrivateChats

from app.core.config import Settings

logger = logging.getLogger(__name__)


async def configure_bot_profile(bot: Bot, settings: Settings) -> None:
    commands = [
        BotCommand(command="start", description="بدء البوت وفتح القائمة الرئيسية"),
        BotCommand(command="help", description="المساعدة وطريقة الاستخدام"),
        BotCommand(command="support", description="التواصل مع فريق الدعم"),
    ]

    await bot.set_my_commands(commands, scope=BotCommandScopeAllPrivateChats())
    await bot.set_my_name(name=settings.bot_display_name)
    await bot.set_my_short_description(short_description=settings.bot_short_description)
    await bot.set_my_description(description=settings.bot_description)
    logger.info("Bot profile and commands configured successfully")
