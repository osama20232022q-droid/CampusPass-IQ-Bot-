from __future__ import annotations

import asyncio
import time
from collections import defaultdict, deque
from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message, TelegramObject

from app.core.constants import RATE_LIMIT_TEXT


class SimpleRateLimitMiddleware(BaseMiddleware):
    """Per-process anti-flood protection for the foundation release.

    A Redis-backed limiter will replace this when the project runs on multiple instances.
    """

    def __init__(self, limit: int, window_seconds: int) -> None:
        self.limit = limit
        self.window_seconds = window_seconds
        self._events: dict[int, deque[float]] = defaultdict(deque)
        self._lock = asyncio.Lock()

    @staticmethod
    def _user_id(event: TelegramObject) -> int | None:
        if isinstance(event, Message) and event.from_user:
            return event.from_user.id
        if isinstance(event, CallbackQuery):
            return event.from_user.id
        return None

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        user_id = self._user_id(event)
        if user_id is None:
            return await handler(event, data)

        now = time.monotonic()
        async with self._lock:
            timestamps = self._events[user_id]
            while timestamps and now - timestamps[0] > self.window_seconds:
                timestamps.popleft()

            if len(timestamps) >= self.limit:
                if isinstance(event, Message):
                    await event.answer(RATE_LIMIT_TEXT)
                elif isinstance(event, CallbackQuery):
                    await event.answer(RATE_LIMIT_TEXT, show_alert=True)
                return None

            timestamps.append(now)

        return await handler(event, data)
