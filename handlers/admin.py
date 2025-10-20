import os
from datetime import timedelta

from aiogram import Router, Bot
from aiogram.filters import Command, CommandObject
from aiogram.types import Message

import config
from middleware.admin import AdminMiddleware
from utils.filemanager import FileManager

admin_router = Router()
admin_router.message.middleware(AdminMiddleware())


@admin_router.message(Command('admin_help'))
async def admin_help(message: Message):
    await message.answer(
        text=f'/set\n/get_id\n/antispam'
    )


@admin_router.channel_post(Command('get_id'))
async def channel_id_to_admin(message: Message, bot: Bot):
    await bot.send_message(
        chat_id=config.ADMIN_ID,
        text=f'ID канала: {message.chat.id}',
    )
    await bot.delete_message(
        chat_id=message.chat.id,
        message_id=message.message_id,
    )


@admin_router.message(Command('set'))
async def set_message(message: Message, command: CommandObject):
    files = [file.rsplit('.', 1)[0] for file in os.listdir('messages') if file.endswith('.txt')]
    msg_text = 'Файлы, которые можешь перезаписать:\n' + '\n'.join(files)
    if command.args:
        filename, data = command.args.split('\n', 1)
        if filename in files:
            await FileManager.write(filename, data=data)
            msg_text = f'Файл {filename} обновлен!'
    await message.answer(
        text=msg_text,
    )


@admin_router.message(Command('antispam'))
async def set_antispam(message: Message, command: CommandObject):
    if command.args and command.args.isdigit():
        config.ANTI_SPAM_SECONDS = timedelta(seconds=int(command.args))
        msg_text = f'Антиспам установлен на {command.args} секунд'
    else:
        msg_text = 'Введите целое число'
    await message.answer(
        text=msg_text,
    )
