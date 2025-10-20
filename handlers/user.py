from aiogram import Router, Bot, F
from aiogram.enums import ChatAction
from aiogram.types import Message

import config
from database import add_user
from keyboards import ikb_moderate, ikb_delete_request
from middleware import AntiSpam

user_router = Router()
user_router.message.middleware(AntiSpam())


@user_router.message(F.text)
async def text_messages(message: Message, bot: Bot):
    await bot.send_chat_action(
        chat_id=message.from_user.id,
        action=ChatAction.TYPING,
    )
    message_to_admin = await bot.send_message(
        chat_id=config.ADMIN_ID,
        text=message.text,
        reply_markup=ikb_moderate(message.from_user.id),
    )
    await message.answer(
        text='Сообщение отправлено на модерацию\nОжидайте ответа!',
        reply_markup=ikb_delete_request(message_to_admin.message_id),
    )
    await add_user(message.from_user.id)
