# Архитектура Web приложения: Django REST + Telegram Bot + Telegram Web App

## Общая архитектура

```
project/
├── backend/                    # Django REST API
│   ├── apps/
│   │   ├── core/              # Общие компоненты
│   │   ├── users/             # Пользователи
│   │   ├── orders/            # Заказы
│   │   └── telegram/          # Интеграция с Telegram
│   ├── config/                # Настройки Django
│   └── manage.py
├── telegram_bot/              # Telegram бот (отдельный сервис)
│   ├── handlers/              # Обработчики команд и сообщений
│   ├── keyboards/             # Клавиатуры бота
│   ├── middleware/            # Middleware для бота
│   └── main.py                # Точка входа бота
├── telegram_webapp/           # Telegram Web App (Frontend)
│   ├── src/
│   │   ├── components/        # React/Vue компоненты
│   │   ├── pages/             # Страницы приложения
│   │   ├── services/          # API клиенты
│   │   └── utils/             # Утилиты
│   └── package.json
├── shared/                    # Общий код (если нужен)
│   ├── models/                # Общие модели данных
│   └── utils/                 # Общие утилиты
├── docker-compose.yml         # Оркестрация всех сервисов
├── .env.example               # Пример переменных окружения
└── README.md
```

## Принципы проектирования

### 1. Разделение ответственности (Separation of Concerns)

- **Backend (Django REST)**: API для всех клиентов (Web, Telegram Bot, Telegram Web App)
- **Telegram Bot**: Отдельный сервис, взаимодействует с Backend через REST API
- **Telegram Web App**: Frontend приложение, работает через Telegram Web App API

### 2. Единая точка входа для бизнес-логики

Вся бизнес-логика должна находиться в Django Backend. Telegram Bot и Web App являются клиентами API.

### 3. Аутентификация и авторизация

- **Django REST**: JWT токены для Web клиентов
- **Telegram Bot**: Использует Telegram User ID для идентификации
- **Telegram Web App**: Использует Telegram Web App Data для верификации

### 4. Обмен данными

- **REST API**: JSON формат
- **Telegram Bot**: Использует python-telegram-bot или aiogram
- **Telegram Web App**: Использует Telegram Web App SDK

## Структура Django Backend

```
backend/
├── apps/
│   ├── core/                  # Общие компоненты
│   │   ├── models.py          # Базовые модели
│   │   ├── permissions.py     # Кастомные permissions
│   │   └── utils.py           # Утилиты
│   ├── users/                 # Пользователи
│   │   ├── models.py          # User модель
│   │   ├── serializers.py     # DRF serializers
│   │   ├── views.py           # API views
│   │   └── urls.py            # URL маршруты
│   ├── orders/                # Заказы
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   └── telegram/              # Telegram интеграция
│       ├── models.py          # TelegramUser, TelegramSession
│       ├── serializers.py
│       ├── views.py           # Webhook для бота
│       └── utils.py           # Верификация Telegram данных
├── config/
│   ├── settings/
│   │   ├── base.py            # Базовые настройки
│   │   ├── development.py     # Для разработки
│   │   └── production.py      # Для продакшена
│   ├── urls.py                # Главный urls.py
│   └── wsgi.py
└── manage.py
```

## Структура Telegram Bot

```
telegram_bot/
├── handlers/
│   ├── commands.py            # Обработка команд (/start, /help)
│   ├── messages.py            # Обработка текстовых сообщений
│   ├── callbacks.py           # Обработка callback_query
│   └── webapp.py              # Обработка Web App кнопок
├── keyboards/
│   ├── inline.py              # Inline клавиатуры
│   └── reply.py               # Reply клавиатуры
├── middleware/
│   ├── auth.py                # Проверка пользователя
│   └── logging.py             # Логирование
├── services/
│   └── api_client.py          # Клиент для Django REST API
├── config.py                  # Конфигурация бота
└── main.py                    # Точка входа
```

## Структура Telegram Web App

```
telegram_webapp/
├── public/
│   └── index.html
├── src/
│   ├── components/
│   │   ├── common/            # Общие компоненты
│   │   └── features/          # Компоненты фич
│   ├── pages/
│   │   ├── HomePage.jsx
│   │   └── OrderPage.jsx
│   ├── services/
│   │   ├── api.js             # API клиент для Django
│   │   └── telegram.js        # Telegram Web App SDK
│   ├── hooks/
│   │   └── useTelegram.js     # React hook для Telegram
│   ├── utils/
│   │   └── auth.js            # Работа с аутентификацией
│   ├── App.jsx
│   └── index.js
├── package.json
└── vite.config.js             # или webpack.config.js
```

## Ключевые моменты для разработки в Cursor

### 1. Переменные окружения

Создайте `.env` файлы для каждого сервиса:

```env
# Backend .env
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
TELEGRAM_BOT_TOKEN=your-bot-token
TELEGRAM_WEBAPP_SECRET=your-webapp-secret

# Telegram Bot .env
BOT_TOKEN=your-bot-token
API_BASE_URL=http://localhost:8000/api/v1
```

### 2. Docker Compose для разработки

```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data

  backend:
    build: ./backend
    command: python manage.py runserver 0.0.0.0:8000
    volumes:
      - ./backend:/app
    ports:
      - "8000:8000"
    depends_on:
      - db
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/myapp

  telegram_bot:
    build: ./telegram_bot
    volumes:
      - ./telegram_bot:/app
    depends_on:
      - backend
    environment:
      - BOT_TOKEN=${BOT_TOKEN}
      - API_BASE_URL=http://backend:8000/api/v1

  telegram_webapp:
    build: ./telegram_webapp
    command: npm run dev
    volumes:
      - ./telegram_webapp:/app
    ports:
      - "3000:3000"
```

### 3. Верификация Telegram Web App данных

В Django создайте middleware или утилиту для верификации данных от Telegram:

```python
# backend/apps/telegram/utils.py
import hmac
import hashlib
import json
from urllib.parse import parse_qsl

def verify_telegram_webapp_data(init_data: str, bot_token: str) -> dict:
    """Верификация данных от Telegram Web App"""
    parsed_data = dict(parse_qsl(init_data))
    hash_value = parsed_data.pop('hash', '')
    
    data_check_string = '\n'.join(f"{k}={v}" for k, v in sorted(parsed_data.items()))
    secret_key = hmac.new(
        key=b"WebAppData",
        msg=bot_token.encode(),
        digestmod=hashlib.sha256
    ).digest()
    
    calculated_hash = hmac.new(
        key=secret_key,
        msg=data_check_string.encode(),
        digestmod=hashlib.sha256
    ).hexdigest()
    
    if calculated_hash != hash_value:
        raise ValueError("Invalid Telegram Web App data")
    
    return json.loads(parsed_data.get('user', '{}'))
```

### 4. API клиент для Telegram Bot

```python
# telegram_bot/services/api_client.py
import httpx
from typing import Optional

class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.client = httpx.AsyncClient(base_url=base_url)
    
    async def get_user_by_telegram_id(self, telegram_id: int):
        response = await self.client.get(f"/users/telegram/{telegram_id}/")
        return response.json()
    
    async def create_order(self, user_id: int, order_data: dict):
        response = await self.client.post(
            f"/orders/",
            json=order_data,
            headers={"X-Telegram-User-ID": str(user_id)}
        )
        return response.json()
```

### 5. React Hook для Telegram Web App

```javascript
// telegram_webapp/src/hooks/useTelegram.js
import { useEffect, useState } from 'react';

export const useTelegram = () => {
  const [tg, setTg] = useState(null);
  const [user, setUser] = useState(null);

  useEffect(() => {
    const tg = window.Telegram?.WebApp;
    if (tg) {
      tg.ready();
      tg.expand();
      setTg(tg);
      setUser(tg.initDataUnsafe?.user);
    }
  }, []);

  return {
    tg,
    user,
    close: () => tg?.close(),
    showAlert: (message) => tg?.showAlert(message),
    showConfirm: (message) => tg?.showConfirm(message),
  };
};
```

## Рекомендации по разработке в Cursor

1. **Монорепозиторий**: Храните все три компонента в одном репозитории для удобства разработки
2. **Общие типы**: Используйте TypeScript/Type Hints для согласованности данных между сервисами
3. **API версионирование**: Используйте версионирование API (`/api/v1/`) для обратной совместимости
4. **Логирование**: Настройте централизованное логирование для всех сервисов
5. **Тестирование**: Создайте тесты для каждого компонента отдельно
6. **CI/CD**: Настройте отдельные пайплайны для каждого сервиса

## Порядок разработки

1. Начните с Django Backend - создайте базовые модели и API
2. Добавьте Telegram интеграцию в Backend (верификация, модели для Telegram пользователей)
3. Разработайте Telegram Bot как клиент API
4. Создайте Telegram Web App с использованием Telegram Web App SDK
5. Интегрируйте все компоненты через Docker Compose
