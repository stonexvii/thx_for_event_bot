from datetime import datetime

from aiogram import Router, Bot
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

import config
from fsm.states import InputMessage, Antispam
from utils import FileManager
from .user import text_messages

fsm_router = Router()


@fsm_router.message(InputMessage.input_text)
async def other_reason_text(message: Message, bot: Bot, state: FSMContext):
    data = await state.get_data()
    await bot.send_message(
        chat_id=data['user_tg_id'],
        text=message.text,
    )
    for message_id in (message.message_id, data['message_id']):
        await bot.delete_message(
            chat_id=config.ADMIN_ID,
            message_id=message_id,
        )
    await state.clear()


@fsm_router.message(Antispam.waiting)
async def antispam(message: Message, bot: Bot, state: FSMContext):
    data = await state.get_data()
    timestamp = datetime.now() - data['message_time']
    if timestamp < config.ANTI_SPAM_SECONDS:
        msg_text = await FileManager.read(
            'antispam',
            antispam=config.ANTI_SPAM_SECONDS.seconds,
            time=(config.ANTI_SPAM_SECONDS - timestamp).seconds,
        )
        await bot.send_message(
            chat_id=message.from_user.id,
            text=msg_text,
        )
    else:
        await state.clear()
        await text_messages(message, bot, state)
