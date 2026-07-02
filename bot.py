import logging
import os
from dotenv import load_dotenv
load_dotenv()
from telegram import Update
from telegram.ext import Application, MessageHandler, CommandHandler, filters, ContextTypes
from agent import generate_invitations

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]

# Принимаем только от Радмира — вставь свой Telegram user_id
ALLOWED_USER_ID = int(os.environ.get("ALLOWED_USER_ID", "0"))


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Напиши мне, кому нужно написать приглашение и на какую встречу.\n\n"
        "Например:\n"
        "«Кирилл Кулаков, основатель БериЗаряд, с ним не знаком. Закрытая встреча клуба»"
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if ALLOWED_USER_ID and user_id != ALLOWED_USER_ID:
        await update.message.reply_text("Нет доступа.")
        return

    user_text = update.message.text
    thinking_msg = await update.message.reply_text("Ищу информацию и пишу...")

    try:
        result = generate_invitations(user_text)
        await thinking_msg.delete()
        # Telegram ограничение — 4096 символов в одном сообщении
        if len(result) <= 4096:
            await update.message.reply_text(result)
        else:
            # Делим по разделителю между вариантами
            parts = result.split("---")
            for part in parts:
                part = part.strip()
                if part:
                    await update.message.reply_text(part)
    except Exception as e:
        logger.exception("Error generating invitations")
        await thinking_msg.edit_text(f"Ошибка: {e}")


def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    logger.info("Bot started")
    app.run_polling()


if __name__ == "__main__":
    main()
