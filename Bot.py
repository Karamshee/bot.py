import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = os.environ["BOT_TOKEN"]

ANIMES = {
    "naruto": ("NARUTO26", -1005997218006),
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    key = context.args[0].lower() if context.args else ""
    if key in ANIMES:
        context.user_data["pending"] = key
        await update.message.reply_text("Updates channel se entry code bhejo:")
    else:
        await update.message.reply_text("Freedom Anime channel se Naruto link use karo.")

async def check_code(update: Update, context: ContextTypes.DEFAULT_TYPE):
    key = context.user_data.get("pending")
    if not key:
        return
    expected_code, chat_id = ANIMES[key]
    if update.message.text.strip().upper() == expected_code:
        link = await context.bot.create_chat_invite_link(
            chat_id=chat_id,
            member_limit=1,
        )
        context.user_data.pop("pending", None)
        await update.message.reply_text(f"Code sahi hai! 1-time link:\n{link.invite_link}")
    else:
        await update.message.reply_text("Galat code! Updates channel check karo.")

app = Application.builder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_code))
app.run_polling()
