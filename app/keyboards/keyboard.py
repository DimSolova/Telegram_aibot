from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Chat')],
    [KeyboardButton(text='Image generate')]
],
    resize_keyboard=True,
    input_field_placeholder='Selected menu items')

cancel = ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text='Cancel')]],
                             resize_keyboard=True)
