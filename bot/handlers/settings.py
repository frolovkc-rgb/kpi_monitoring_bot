from telegram import Update
from telegram.ext import CommandHandler, ContextTypes

DEFAULT_THRESHOLDS = {
    "cr_drop_pct": 20,
    "cac_growth_pct": 25
}

async def settings(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.setdefault("thresholds", DEFAULT_THRESHOLDS.copy())
    t = context.user_data["thresholds"]

    await update.message.reply_text(
        "⚙️ Текущие пороги алертов:\n"
        f"- Падение CR: {t['cr_drop_pct']}%\n"
        f"- Рост CAC: {t['cac_growth_pct']}%\n\n"
        "Чтобы изменить, напиши, например:\n"
        "`CR=15 CAC=30`",
        parse_mode="Markdown"
    )

settings_handler = CommandHandler("settings", settings)