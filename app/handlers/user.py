from decimal import Decimal

from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from app.generators import ai_generate, gpt_image
import app.keyboards.keyboard as kb
from app.states import Chat, Image
from app.database.requests import set_user, get_user,calculate

user_router = Router()

class Gen(StatesGroup):
    wait = State()

@user_router.message(F.text == 'Cancel')
@user_router.message(CommandStart())
async def cmd_start(message:Message, state:FSMContext):
    await set_user(message.from_user.id)
    await message.answer('Welcome !', reply_markup=kb.main)
    await state.clear()

@user_router.message(F.text == 'Chat')
async def chatting(message: Message, state:FSMContext):
    user = await get_user(message.from_user.id)
    if Decimal(user.balance) > 0:
        await state.set_state(Chat.text)
        await message.answer('Enter the Question?',reply_markup=kb.cancel)
    else:
        await message.answer('Not enough funds on balance')


@user_router.message(Chat.text)
async def chat_response(message:Message,state:FSMContext):
    user = await get_user(message.from_user.id)
    if Decimal(user.balance) > 0:
        await state.set_state(Chat.wait)
        response = await ai_generate(message.text)
        await calculate(message.from_user.id, response['usage'], 'gpt-4o')
        await message.answer(response['response'])
        await state.set_state(Chat.text)
    else:
        await message.answer('Not enough funds on balance')

@user_router.message(Chat.wait)
async def wait_wait(message:Message):
    await message.answer('Ваше сообщение генерируется подождите.')

 # Image generate
@user_router.message(F.text == 'Image generate')
async def chatting(message: Message, state: FSMContext):
    user = await get_user(message.from_user.id)
    if Decimal(user.balance) > 0:
        await state.set_state(Image.text)
        await message.answer('Enter the Question?', reply_markup=kb.cancel)
    else:
        await message.answer('Not enough funds on balance')


@user_router.message(Image.text)
async def chat_response(message: Message, state: FSMContext):
    user = await get_user(message.from_user.id)
    if Decimal(user.balance) > 0:
        await state.set_state(Image.wait)
        response = await gpt_image(message.text)
        await calculate(message.from_user.id, '1', 'gpt-4o')
        await message.answer(response['response'])
        await state.set_state(Image.text)
    else:
        await message.answer('Not enough funds on balance')


@user_router.message(Image.wait)
async def wait_wait(message: Message):
    await message.answer('Ваше сообщение генерируется подождите.')