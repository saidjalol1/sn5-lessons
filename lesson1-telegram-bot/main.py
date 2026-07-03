from telegram.ext import Updater, CommandHandler
from handlers import start, movies, button_handler
from telegram.ext import CallbackQueryHandler

# Updater , Telegram bot server ga ulanadi va xabarlarni qabul qiladi
updater = Updater('8539901626:AAEU1h7ThRqDb1E4am0kPid_ZzdSjEppwUo', use_context=True)

# Dispatcher , xabarlarni qabul qiladi va tegishli handlerga yuboradi
dp = updater.dispatcher

# Handler, /start komandasi kelganda start funksiyasini chaqiradi
dp.add_handler(CommandHandler("start", start))

# Handler, /movie komandasi kelganda movies funksiyasini chaqiradi
dp.add_handler(CommandHandler("movie", movies))

# Handler, inline tugmalar bosilganda button_handler funksiyasini chaqiradi
dp.add_handler(CallbackQueryHandler(button_handler))

# Botni ishga tushirish
updater.start_polling()

updater.idle()
    