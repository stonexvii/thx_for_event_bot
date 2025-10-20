import os

import aiosqlite

DB_PATH = os.path.join('database', 'moderate_users.db')


async def create_table():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            '''CREATE TABLE IF NOT EXISTS moderate_users (
            tg_id INTEGER PRIMARY KEY,
            last_message TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )''',
        )
        await db.commit()


async def get_user(user_tg_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT * FROM moderate_users WHERE tg_id = ?", (user_tg_id,)) as cursor:
            user = await cursor.fetchone()
            return user


async def all_users():
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT * FROM moderate_users") as cursor:
            users = await cursor.fetchall()
            return {user[0] for user in users}


async def add_user(user_tg_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(f'INSERT OR IGNORE INTO moderate_users (tg_id) VALUES (?)', (user_tg_id,))
        await db.commit()


async def remove_user(user_tg_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(f'DELETE FROM moderate_users WHERE tg_id = ?', (user_tg_id,))
        await db.commit()
