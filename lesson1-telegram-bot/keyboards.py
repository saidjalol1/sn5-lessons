from telegram import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup


def main_menu():
    keyboard = [
        [KeyboardButton("/movie")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)


def movie_menu():
    keyboard = [
        [
            InlineKeyboardButton("🎬 Action", callback_data="action"),
            InlineKeyboardButton("😂 Comedy", callback_data="comedy"),
        ],
        [
            InlineKeyboardButton("🎭 Drama", callback_data="drama"),
            InlineKeyboardButton("😱 Horror", callback_data="horror"),
        ]
    ]

    return InlineKeyboardMarkup(keyboard) 