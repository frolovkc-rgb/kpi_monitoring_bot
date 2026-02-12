import logging
from telegram.ext import Application
from config.settings import BOT_TOKEN
from bot.handlers.basic import start_handler, help_handler
from bot.handlers.upload import upload_handler
from bot.handlers.settings import settings_handler

logging.basicConfig(level=logging.INFO)

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(start_handler)
    app.add_handler(help_handler)
    app.add_handler(settings_handler)
    app.add_handler(upload_handler)

    app.run_polling()

if __name__ == "__main__":
    main()