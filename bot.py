from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message

    if msg.video:
        file = await context.bot.get_file(msg.video.file_id)
        await msg.reply_text(f"Download link:\n{file.file_path}")
    else:
        await msg.reply_text("Send me a video 📹")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.ALL, handle))

app.run_polling()
