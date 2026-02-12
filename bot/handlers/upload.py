import os
import pandas as pd
from telegram import Update
from telegram.ext import MessageHandler, ContextTypes, filters
from bot.services.kpi_analysis import analyze_kpis

DATA_DIR = "data"

async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    document = update.message.document
    if not document.file_name.endswith(".csv"):
        await update.message.reply_text("❌ Поддерживаются только CSV-файлы.")
        return

    file = await document.get_file()
    file_path = os.path.join(DATA_DIR, document.file_name)
    await file.download_to_drive(file_path)

    df = pd.read_csv(file_path)
    thresholds = context.user_data.get("thresholds", {})

    report = analyze_kpis(df, thresholds)
    await update.message.reply_text(report)

upload_handler = MessageHandler(filters.Document.ALL, handle_document)