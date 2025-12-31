from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler

TOKEN = "7317260194:AAG70ukFCyeDMzeu5dzM6cDnM8VHKr0Na98"

def start(update, context):
    keyboard = [
        [InlineKeyboardButton("🎮 یونیتی", callback_data="unity")],
        [InlineKeyboardButton("🎬 انیمیشن", callback_data="animation")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data="back")]
    ]
    update.message.reply_text(
        "👋 خوش اومدی!\nچی میخوای؟",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

def menu_handler(update, context):
    query = update.callback_query
    query.answer()

    if query.data == "unity":
        query.edit_message_text(
            "🎮 بخش یونیتی\n(به‌زودی مدل‌ها اضافه میشن)",
            reply_markup=InlineKeyboardMarkup(
                [[InlineKeyboardButton("🔙 بازگشت", callback_data="back")]]
            )
        )

    elif query.data == "animation":
        query.edit_message_text(
            "🎬 بخش انیمیشن\n(به‌زودی مدل‌ها اضافه میشن)",
            reply_markup=InlineKeyboardMarkup(
                [[InlineKeyboardButton("🔙 بازگشت", callback_data="back")]]
            )
        )

    elif query.data == "back":
        keyboard = [
            [InlineKeyboardButton("🎮 یونیتی", callback_data="unity")],
            [InlineKeyboardButton("🎬 انیمیشن", callback_data="animation")]
        ]
        query.edit_message_text(
            "🔙 منوی اصلی",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CallbackQueryHandler(menu_handler))

    print("🤖 Bot is running...")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
