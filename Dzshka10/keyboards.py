from telebot import types


def main_keyboard() -> types.ReplyKeyboardMarkup:
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row(types.KeyboardButton("Маша"), types.KeyboardButton("Валерія"))
    keyboard.row(types.KeyboardButton("Міша"), types.KeyboardButton("Вишняк"))
    keyboard.row(types.KeyboardButton("Вороги"), types.KeyboardButton("Магазин"))
    keyboard.row(types.KeyboardButton("Допомога"), types.KeyboardButton("/about"))
    return keyboard