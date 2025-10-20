from typing import Callable, Dict, Any, Awaitable

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

import config
from database import get_user
from utils import FileManager


class AntiSpam(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        update: TelegramObject,
        data: Dict[str, Any]
    ) -> Any:
        user = await get_user(update.from_user.id)
        if not user:
            result = await handler(update, data)
            return result
        msg_text = await FileManager.read('antispam')
        await update.answer(
            text=msg_text,
        )
