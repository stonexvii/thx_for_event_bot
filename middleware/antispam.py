from typing import Callable, Dict, Any, Awaitable

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

import config
from database import get_user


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
        await update.answer(
            text='Ваше сообщение на модерации\nДождитесь обработки текущего сообщения перед отправкой следующего',
        )
