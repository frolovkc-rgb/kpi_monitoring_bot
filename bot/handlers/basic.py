from telegram import Update
from telegram.ext import CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📊 KPI Monitoring Bot\n\n"
        "Бот для контроля продуктовых и маркетинговых метрик "
        "(Facebook Ads и Google Ads).\n\n"
        "Загрузи CSV с дневными метриками или задай пороги алертов."
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Доступные команды:\n"
        "/start — начало работы\n"
        "/help — справка\n"
        "/settings — настройка порогов\n\n"
        "Отправь CSV-файл с дневными метриками Facebook / Google."
    )

start_handler = CommandHandler("start", start)
help_handler = CommandHandler("help", help_cmd)