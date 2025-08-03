import asyncio
import os

from aiogram import Bot, Dispatcher
from config import TOKEN

from app.handlers.user import user_router
from app.handlers.admin import admin_router
from app.handlers.user import user_router
from app.database.models import async_main

async def main():
    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    dp.include_routers(user_router, admin_router)
    dp.startup.register(on_startup)
    await dp.start_polling(bot)

async def on_startup(dispatcher:Dispatcher):
    await async_main()


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass