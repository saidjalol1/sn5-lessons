from telegram import Update
from telegram.ext import CallbackContext
from keyboards import movie_menu, main_menu
from data import movies as movie_list
import random

# Funksiya, /start komandasi kelganda ishlaydi
def start(update, context):
    update.message.reply_text(
        "Salom! Movie botga xush kelibsiz 🎬", 
        reply_markup=main_menu())
    
    
# Funksiya, /movie komandasi kelganda ishlaydi    
def movies(update, context):
    update.message.reply_text(
        "🎥 Kategoriya tanlang:",
        reply_markup=movie_menu()
    )
    

# Funksiya, inline tugmalar bosilganda ishlaydi
def button_handler(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()

    category = query.data  # action, comedy, drama, horror

    
    if category in movie_list:
        film = random.choice(movie_list[category])
        text = f"🎬 Tavsiya:\n{film}"
    else:
        text = "❌ Noma'lum kategoriya"

    query.edit_message_text(text=text)
