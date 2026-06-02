import logging

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

from bot.config import Settings
from bot.db import ProductRepository


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = (
        "Привет! Отправь ID товара или его название, и я сохраню запрос в базу данных."
    )
    await update.message.reply_text(message)


async def save_product_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    if not update.message or not update.message.text:
        return

    text = update.message.text.strip()
    if not text:
        await update.message.reply_text("Пустое сообщение нельзя сохранить.")
        return

    repository: ProductRepository = context.bot_data["repository"]
    saved = repository.save_product(
        query=text,
        user_id=update.effective_user.id,
        username=update.effective_user.username,
    )

    await update.message.reply_text(
        f"Сохранил: {saved.get('query', text)}\nID записи: {saved.get('id', 'unknown')}"
    )


def main() -> None:
    Settings.validate()

    repository = ProductRepository(Settings.supabase_url, Settings.supabase_key)
    application = Application.builder().token(Settings.telegram_bot_token).build()
    application.bot_data["repository"] = repository

    application.add_handler(CommandHandler("start", start_handler))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, save_product_handler))

    logger.info("Bot started...")
    application.run_polling()


if __name__ == "__main__":
    main()
