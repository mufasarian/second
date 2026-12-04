import logging
import os
from hashlib import sha256

from telegram import Update
from telegram.error import InvalidToken
from telegram.ext import Application, CommandHandler, ContextTypes

LOGGER = logging.getLogger(__name__)
START_REPLY = "Привет! Бот работает."


class TokenRedactingFormatter(logging.Formatter):
    def __init__(self, token: str) -> None:
        super().__init__("%(asctime)s %(levelname)s %(message)s")
        self.token = token

    def format(self, record: logging.LogRecord) -> str:
        return super().format(record).replace(self.token, "[скрыто]")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    if message is not None:
        await message.reply_text(START_REPLY)


async def log_startup(application: Application) -> None:
    LOGGER.info("Подключён к Telegram как @%s", application.bot.username)


def main() -> None:
    token = os.environ.get("BOT_TOKEN", "").strip()
    if not token:
        raise SystemExit("Укажи BOT_TOKEN от BotFather в настройках окружения.")

    public_url = os.environ.get("RENDER_EXTERNAL_URL", "").rstrip("/")
    webhook_secret = os.environ.get("WEBHOOK_SECRET", "")
    if public_url and not webhook_secret:
        raise SystemExit("Укажи WEBHOOK_SECRET в настройках Render.")

    handler = logging.StreamHandler()
    handler.setFormatter(TokenRedactingFormatter(token))
    logging.basicConfig(level=logging.INFO, handlers=[handler])
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)

    application = Application.builder().token(token).post_init(log_startup).build()
    application.add_handler(CommandHandler("start", start))
    try:
        if public_url:
            application.run_webhook(
                listen="0.0.0.0",
                port=int(os.environ.get("PORT", "10000")),
                url_path="telegram",
                webhook_url=f"{public_url}/telegram",
                secret_token=sha256(webhook_secret.encode("utf-8")).hexdigest(),
                allowed_updates=[Update.MESSAGE],
            )
        else:
            application.run_polling(allowed_updates=[Update.MESSAGE])
    except InvalidToken:
        raise SystemExit("Telegram отклонил BOT_TOKEN. Проверь настройки окружения.") from None


if __name__ == "__main__":
    main()
