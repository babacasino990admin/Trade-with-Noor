import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.getenv("BOT_TOKEN")
REGISTRATION_LINK = os.getenv("REGISTRATION_LINK", "YOUR_REGISTRATION_LINK")
VIP_GROUP_LINK = os.getenv("VIP_GROUP_LINK", "YOUR_VIP_GROUP_LINK")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🔗 Register Account", url=REGISTRATION_LINK)],
        [InlineKeyboardButton("🆔 Submit Trader ID", callback_data="trader_id")],
    ]

    await update.message.reply_text(
        "السلام علیکم! 👋\n\n"
        "Trade with Noor Verification Bot میں خوش آمدید۔\n\n"
        "1️⃣ پہلے Register Account پر کلک کریں۔\n"
        "2️⃣ Account بنانے کے بعد Submit Trader ID پر کلک کریں۔",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "trader_id":
        context.user_data["waiting_for_id"] = True

        await query.message.reply_text(
            "🆔 اپنا Trader ID یہاں send کریں۔"
        )


async def receive_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.user_data.get("waiting_for_id"):
        return

    trader_id = update.message.text.strip()

    context.user_data["waiting_for_id"] = False
    context.user_data["trader_id"] = trader_id

    await update.message.reply_text(
        "⏳ آپ کا Trader ID receive ہو گیا ہے۔\n\n"
        f"Trader ID: {trader_id}\n\n"
        "آپ کی verification ابھی pending ہے۔"
    )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, receive_message)
    )

    print("Trade with Noor Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
