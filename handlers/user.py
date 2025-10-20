from datetime import datetime

from aiogram import Router, Bot, F
from aiogram.enums import ChatAction
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

import config
from fsm.states import Antispam
from keyboards import ikb_moderate

user_router = Router()


@user_router.message(F.text)
async def text_messages(message: Message, bot: Bot, state: FSMContext):
    await bot.send_chat_action(
        chat_id=message.from_user.id,
        action=ChatAction.TYPING,
    )
    await bot.send_message(
        chat_id=config.ADMIN_ID,
        text=message.text,
        reply_markup=ikb_moderate(message.from_user.id),
    )
    await message.answer(
        text='Сообщение отправлено на модерацию\nОжидайте ответа!'
    )
    await state.set_state(Antispam.waiting)
    await state.update_data(
        {
            'message_time': datetime.now(),
        }
    )
