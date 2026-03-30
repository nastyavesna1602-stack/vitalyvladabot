import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = "8662121335:AAHr1oCUTw7lfr9BxkRfAVSEZHhBhjAk1Wc"
CHANNEL_USERNAME = "@vitaly_vlada"
GUIDE_URL = "https://reminiscent-cave-2bc.notion.site/7-333958fd5d8780aba3f3f02f0b28bf09?source=copy_link"

logging.basicConfig(level=logging.INFO)

async def check_subscription(user_id: int, context: ContextTypes.DEFAULT_TYPE) -> bool:
    try:
        member = await context.bot.get_chat_member(chat_id=CHANNEL_USERNAME, user_id=user_id)
        return member.status in ["member", "administrator", "creator"]
    except Exception:
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    first_name = update.effective_user.first_name or "друг"

    is_subscribed = await check_subscription(user_id, context)

    if is_subscribed:
        await update.message.reply_text(
            f"Привет, {first_name}! ✅\n\n"
            f"Подписка подтверждена. Держи свой гайд 👇\n\n"
            f"{GUIDE_URL}"
        )
    else:
        keyboard = [
            [InlineKeyboardButton("📢 Подписаться на канал", url=f"https://t.me/{CHANNEL_USERNAME.lstrip('@')}")],
            [InlineKeyboardButton("✅ Я подписался — проверить", callback_data="check_sub")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.message.reply_text(
            f"Привет, {first_name}! 👋\n\n"
            f"Чтобы получить гайд, сначала подпишись на канал {CHANNEL_USERNAME}.\n\n"
            f"После подписки нажми кнопку ниже 👇",
            reply_markup=reply_markup
        )

async def check_sub_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    first_name = query.from_user.first_name or "друг"

    is_subscribed = await check_subscription(user_id, context)

    if is_subscribed:
        await query.edit_message_text(
            f"✅ Подписка подтверждена!\n\n"
            f"Держи свой гайд, {first_name} 👇\n\n"
            f"{GUIDE_URL}"
        )
    else:
        keyboard = [
            [InlineKeyboardButton("📢 Подписаться на канал", url=f"https://t.me/{CHANNEL_USERNAME.lstrip('@')}")],
            [InlineKeyboardButton("✅ Я подписался — проверить", callback_data="check_sub")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await query.edit_message_text(
            f"❌ Подписка не найдена.\n\n"
            f"Убедись, что подписался на {CHANNEL_USERNAME} и попробуй снова 👇",
            reply_markup=reply_markup
        )

if __name__ == "__main__":
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check_sub_callback, pattern="^check_sub$"))
    print("Бот запущен...")
    app.run_polling()
