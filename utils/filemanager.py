import os

import aiofiles


class FileManager:

    @staticmethod
    async def read(*args, **kwargs):
        path = os.path.join('messages', *args)
        if not path.endswith('.txt'):
            path += '.txt'
        async with aiofiles.open(path, 'r', encoding='UTF-8') as file:
            response = await file.read()
        return response.strip().format(**kwargs)

    @staticmethod
    async def write(*args, data: str):
        path = os.path.join(*args)
        if not path.endswith('.txt'):
            path += '.txt'
        async with aiofiles.open(path, 'w', encoding='UTF-8') as file:
            await file.write(data)
