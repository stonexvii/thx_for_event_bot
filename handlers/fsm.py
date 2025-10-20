from aiogram import Router, Bot
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

import config
from database import remove_user
from fsm.states import InputMessage
from utils import FileManager

fsm_router = Router()


@fsm_router.message(InputMessage.input_text)
async def other_reason_text(message: Message, bot: Bot, state: FSMContext):
    data = await state.get_data()
    msg_text = await FileManager.read('refusal', reason=message.text)
    await bot.send_message(
        chat_id=data['user_tg_id'],
        text=msg_text,
    )
    for message_id in (message.message_id, data['message_id']):
        await bot.delete_message(
            chat_id=config.ADMIN_ID,
            message_id=message_id,
        )
    await state.clear()
    await remove_user(data['user_tg_id'])
