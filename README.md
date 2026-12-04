# Telegram-бот на бесплатном тарифе Render

Render собирает Docker-образ из этой ветки, выдаёт HTTPS-адрес и запускает приложение. Бот регистрирует этот адрес в Telegram и отвечает на `/start`.

1. Открой [Deploy to Render](https://render.com/deploy?repo=https%3A%2F%2Fgithub.com%2Fmufasarian%2Fsecond%2Ftree%2Frender-free) и войди в Render.
2. Проверь, что в сводке указан один **Web Service** с планом **Free**. В `BOT_TOKEN` введи токен от [BotFather](https://t.me/BotFather). Секрет вебхука Render сгенерирует автоматически.
3. Подтверди развёртывание. После статуса **Live** открой своего бота в Telegram и отправь `/start`. Ожидаемый ответ — «Привет! Бот работает.»

Render переводит бесплатный сервис в сон после 15 минут без входящих запросов. Первое сообщение после паузы может прийти с задержкой. Подробнее в [условиях бесплатного тарифа](https://render.com/docs/free).

Для локального запуска этого же кода через polling скопируй `.env.example` в `.env`, заполни `BOT_TOKEN` и выполни `docker compose up -d --build`. Используй отдельного бота для локальных проверок, если его вебхук уже подключён к Render.

Инструкция для виртуальной машины Yandex Cloud находится в [ветке `main`](https://github.com/mufasarian/second/tree/main).
