import logging
import os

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
        raise SystemExit("Укажи BOT_TOKEN от BotFather в файле .env.")

    handler = logging.StreamHandler()
    handler.setFormatter(TokenRedactingFormatter(token))
    logging.basicConfig(level=logging.INFO, handlers=[handler])
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)

    application = Application.builder().token(token).post_init(log_startup).build()
    application.add_handler(CommandHandler("start", start))
    try:
        application.run_polling(allowed_updates=[Update.MESSAGE])
    except InvalidToken:
        raise SystemExit("Telegram отклонил BOT_TOKEN. Проверь значение в .env.") from None


if __name__ == "__main__":
    main()
