# SRM Cloud Bot

Telegram-бот отвечает на `/start` сообщением «Привет! Бот работает.». Открой [@srm_cloud_bot в Telegram](https://t.me/srm_cloud_bot).

| Компонент | Роль в проекте |
| --- | --- |
| GitHub | Ветка `main` хранит код и конфигурацию развёртывания |
| Docker | `Dockerfile` собирает образ из `bot.py` и `requirements.txt` |
| Render Free | Запускает образ и предоставляет HTTPS-адрес для вебхука Telegram |
| Docker Compose | Запускает тот же образ в режиме polling на компьютере или виртуальной машине Yandex Cloud |
| Telegram | Доставляет боту команду и показывает ответ пользователю |

## Запуск на Render

1. Открой [Deploy to Render](https://render.com/deploy?repo=https%3A%2F%2Fgithub.com%2Fmufasarian%2Fsecond). Blueprint использует `render.yaml` из ветки `main`.
2. Выбери **Free** и введи токен [BotFather](https://t.me/BotFather) в поле `BOT_TOKEN`. Render автоматически создаст секрет для проверки входящих запросов Telegram.
3. После статуса **Live** отправь боту `/start`. Для обновления уже запущенного сервиса выбери **Manual Deploy → Deploy latest commit**.

Бесплатный сервис засыпает после 15 минут без запросов. Первое сообщение после паузы может прийти с задержкой. [Условия Render Free](https://render.com/docs/free)

## Запуск через Docker Compose

Для проверки на компьютере подойдёт установленный Docker с Compose. Для серверного запуска можно использовать Ubuntu 24.04 в Yandex Compute Cloud. Стоимость виртуальной машины, диска и публичного IP рассчитывается в Yandex Cloud. [Документация Yandex Compute Cloud](https://yandex.cloud/ru-kz/docs/compute/quickstart/quick-create-linux)

На новой ВМ установи Docker и Git.

```bash
sudo apt update
sudo apt install -y git nano docker.io docker-compose-v2
sudo systemctl enable --now docker
```

Скачай проект и заполни `BOT_TOKEN` в локальном файле `.env`.

```bash
git clone https://github.com/mufasarian/second.git
cd second
test -e .env || install -m 600 .env.example .env
nano .env
```

На ВМ запусти контейнер и проверь журнал.

```bash
sudo docker compose up -d --build
sudo docker compose logs --tail=30 bot
```

На компьютере с Docker Desktop эти команды выполняются без `sudo`. Для локальной проверки параллельно с Render используй токен отдельного тестового бота. Telegram принимает обновления для одного токена через один способ доставки одновременно.
