from aiogram.fsm.state import State, StatesGroup


class InputMessage(StatesGroup):
    input_text = State()


class Antispam(StatesGroup):
    waiting = State()
    under_moderate = State()
