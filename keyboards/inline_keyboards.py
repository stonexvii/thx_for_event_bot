from aiogram.utils.keyboard import InlineKeyboardBuilder

from .buttons import ADMIN_BUTTONS
from .buttons import AdminButton, UserButton


def ikb_moderate(user_tg_id: int):
    keyboard = InlineKeyboardBuilder()
    for callback, button in ADMIN_BUTTONS.items():
        keyboard.button(
            **AdminButton(button.text, callback, user_tg_id).as_kwargs(),
        )
    keyboard.button(
        **AdminButton('✅ Опубликовать', 'publish', user_tg_id).as_kwargs(),
    )
    keyboard.button(
        **AdminButton('❌ Иная причина', 'other', user_tg_id).as_kwargs(),
    )
    keyboard.adjust(1)
    return keyboard.as_markup()


def ikb_delete_request(message_id: int):
    keyboard = InlineKeyboardBuilder()
    keyboard.button(
        **UserButton('Убрать с модерации', 'cancel', message_id).as_kwargs(),
    )
    keyboard.adjust(1)
    return keyboard.as_markup()
