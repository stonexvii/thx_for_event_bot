from aiogram.filters.callback_data import CallbackData


class AdminCallback(CallbackData, prefix='AC'):
    button: str
    user_tg_id: int
