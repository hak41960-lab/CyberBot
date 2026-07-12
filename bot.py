from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8905203433:AAFZnE5xu3NgSIdBpZLm11DPieSqRSw-DIo"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أي المرادي عامله اي يا أسما 👈🏻👉🏻🙃")
    await update.message.reply_text("عندك كام سنه 😌🎀")
    await update.message.reply_text("سكنه فين 🙃")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()
    if "عامل" in text:
        await update.message.reply_text("انا تمام يا أسما وانتي؟ 😊")
    elif "سنه" in text:
        await update.message.reply_text("قوليلي انتي الاول 😂")
    elif "سكنه" in text:
        await update.message.reply_text("انا ساكن في قلب أسما 🙈❤️")
    else:
        await update.message.reply_text("قولي حاجة تاني يا أسما 💕")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
    app.run_polling()

if __name__ == '__main__':
    main()
