from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from database import remove_user
from utils.filemanager import FileManager

command_router = Router()


@command_router.message(Command('start', 'help', 'rules'))
async def all_commands(message: Message):
    msg_text = await FileManager.read(message.text[1:])
    await message.answer(
        text=msg_text,
        disable_web_page_preview=True,
    )


@command_router.message(Command('reset'))
async def all_commands(message: Message):
    await remove_user(message.from_user.id)
