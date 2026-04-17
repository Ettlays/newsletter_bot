from telebot import types

START_KEYBOARD = types.InlineKeyboardMarkup()
START_KEYBOARD_BUTTONS = ( types.InlineKeyboardButton("Общие📰", callback_data="general"),
 types.InlineKeyboardButton("Мир🌍", callback_data="world"),
 types.InlineKeyboardButton("Национальные новости🎌", callback_data="nation"),
 types.InlineKeyboardButton("Бизнес🕴️", callback_data="business"),
 types.InlineKeyboardButton("Технологии🤖", callback_data="technology"),
 types.InlineKeyboardButton("Развлечения🎆", callback_data="entertainment"),
types.InlineKeyboardButton("Спорт⚽", callback_data="sports"),
 types.InlineKeyboardButton("Наука🔬", callback_data="science"),
types.InlineKeyboardButton("Здоровье🧑‍⚕️", callback_data="health"))

def render_start_markup():
    for i in START_KEYBOARD_BUTTONS:
        START_KEYBOARD.add(i)
    return START_KEYBOARD