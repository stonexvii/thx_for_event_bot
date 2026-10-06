from aiogram import Router, Bot
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

import config
from database import remove_user
from fsm.states import InputMessage
from keyboards.buttons import ADMIN_BUTTONS
from keyboards.callback_data import AdminCallback, UserCallback
from utils import FileManager

callback_router = Router()


@callback_router.callback_query(AdminCallback.filter())
async def moderate_result(callback: CallbackQuery, callback_data: AdminCallback, bot: Bot, state: FSMContext):
    if callback_data.button in ADMIN_BUTTONS:
        msg_text = await FileManager.read('refusal', reason=ADMIN_BUTTONS[callback_data.button].reason)
        await bot.send_message(
            chat_id=callback_data.user_tg_id,
            text=msg_text,
        )
        await bot.delete_message(
            chat_id=callback.from_user.id,
            message_id=callback.message.message_id,
        )
        await callback.answer(
            text=f'{ADMIN_BUTTONS[callback_data.button].reason}',
            show_alert=True,
        )
        await remove_user(callback_data.user_tg_id)
    elif callback_data.button == 'publish':
        await bot.send_message(
            chat_id=config.CHANNEL_ID,
            text=callback.message.text,
            entities=callback.message.entities,
        )
        await bot.delete_message(
            chat_id=callback.from_user.id,
            message_id=callback.message.message_id,
        )
        await callback.answer(
            text='Сообщение опубликовано!',
            show_alert=True,
        )
        await bot.send_message(
            chat_id=callback_data.user_tg_id,
            text='Ваше сообщение опубликовано в канале и ссылка!',
        )
        await remove_user(callback_data.user_tg_id)
    elif callback_data.button == 'other':
        await state.set_state(InputMessage.input_text)
        await state.update_data(
            {
                'message_id': callback.message.message_id,
                'user_tg_id': callback_data.user_tg_id,
            }
        )
        await callback.answer(
            text='Введи текст',
        )


@callback_router.callback_query(UserCallback.filter())
async def moderate_result(callback: CallbackQuery, callback_data: UserCallback, bot: Bot, state: FSMContext):
    await remove_user(callback.from_user.id)
    await callback.answer(
        text='Мы удалили твое сообщение из списка модерации',
        show_alert=True,
    )
    try:
        await bot.delete_message(
            chat_id=config.ADMIN_ID,
            message_id=callback_data.message_id,
        )
    except:
        pass
    try:
        await bot.delete_message(
            chat_id=callback.from_user.id,
            message_id=callback.message.message_id,
        )
    except:
        pass
