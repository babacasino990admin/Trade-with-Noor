import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "السلام علیکم! 👋\n\n"
        "Trade with Noor Bot میں خوش آمدید۔"
    )

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("Bot چل رہا ہے...")
    app.run_polling()

if __name__ == "__main__":
    main()
