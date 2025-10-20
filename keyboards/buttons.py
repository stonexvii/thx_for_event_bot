from collections import namedtuple

from .callback_data import AdminCallback

Button = namedtuple('Button', ['text', 'reason'])

ADMIN_BUTTONS = {
    'personal': Button('Персональные данные', 'Персональные данные'),
    'ads': Button('Реклама', 'Убери рекламу'),
    'religion': Button('Религия', 'Не упоминай в суе'),
}


class AdminButton:

    def __init__(self, text: str, callback: str, user_tg_id: int):
        self.text = text
        self.callback_data = AdminCallback(
            button=callback,
            user_tg_id=user_tg_id,
        )

    def as_kwargs(self):
        return self.__dict__
