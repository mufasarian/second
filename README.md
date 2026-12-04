# second

## Telegram-бот в Yandex Cloud

Код хранится в GitHub. Docker Compose собирает образ и запускает бота на виртуальной машине Yandex Compute Cloud. Бот получает сообщения через Telegram Bot API в режиме polling и отвечает на `/start`.

### Первый запуск

1. Создай бота через [BotFather](https://t.me/BotFather) и получи токен.
2. Подключись к виртуальной машине с Ubuntu 24.04 по SSH. Для получения сообщений контейнеру нужен исходящий доступ в интернет. Для SSH разреши входящий TCP-порт 22 со своего IP.
3. Установи Git, Docker и Docker Compose на виртуальной машине.

   ```bash
   sudo apt update
   sudo apt install -y git nano docker.io docker-compose-v2
   sudo systemctl enable --now docker
   ```

4. Склонируй репозиторий на виртуальную машину.

   ```bash
   git clone https://github.com/mufasarian/second.git
   cd second
   ```
5. Создай `.env` из шаблона и впиши токен после `BOT_TOKEN=`. Храни этот файл на виртуальной машине.

   ```bash
   test -e .env || install -m 600 .env.example .env
   nano .env
   sudo docker compose up -d --build
   sudo docker compose logs --tail=30 bot
   ```

6. Открой бота в Telegram и отправь `/start`. Ожидаемый ответ — «Привет! Бот работает.»

### Обновление после изменений на GitHub

В папке проекта выполни:

```bash
git pull --ff-only
sudo docker compose up -d --build
sudo docker compose ps
```

Для одного токена запускай один экземпляр бота. Если Telegram возвращает конфликт при получении сообщений, останови предыдущий экземпляр, например запущенный на ноутбуке.
