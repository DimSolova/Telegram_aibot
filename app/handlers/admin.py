from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram.filters import Filter

from app.states import Newsletter
from app.database.requests import get_users

admin_router = Router()

class Admin(Filter):
    def __init__(self):
        pass

    async def __call__(self, message:Message):
        return message.from_user.id in [986965345]

@admin_router.message(Admin(),Command('newsletter'))
async def newsletter(message:Message, state:FSMContext):
    await state.set_state(Newsletter.message)
    await message.answer("Enter a message for distribution")

@admin_router.message(Newsletter.message)
async def newsletter_message(message: Message, state:FSMContext):
    await state.clear()
    await message.answer('The mailing has been started')
    users = await get_users()
    for user in users:
        try:
            await message.send_copy(chat_id=user.tg_id)
        except Exception as e:
            print(e)
    await message.answer('The mailing has been completed')

