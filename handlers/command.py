from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from utils.filemanager import FileManager

command_router = Router()


@command_router.message(Command('start', 'help', 'rules'))
async def all_commands(message: Message):
    msg_text = await FileManager.read(message.text[1:])
    await message.answer(
        text=msg_text,
    )
