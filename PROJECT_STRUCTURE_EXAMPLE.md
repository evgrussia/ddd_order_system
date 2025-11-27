# Пример структуры проекта для Django REST + Telegram Bot + Telegram Web App

## Полная структура директорий

```
my_project/
├── backend/                           # Django REST API
│   ├── apps/
│   │   ├── __init__.py
│   │   ├── core/                     # Общие компоненты
│   │   │   ├── __init__.py
│   │   │   ├── models.py             # Базовые модели (BaseModel, TimestampMixin)
│   │   │   ├── permissions.py        # Кастомные permissions
│   │   │   ├── pagination.py         # Кастомная пагинация
│   │   │   └── utils.py              # Общие утилиты
│   │   │
│   │   ├── users/                    # Пользователи
│   │   │   ├── __init__.py
│   │   │   ├── models.py             # User модель
│   │   │   ├── serializers.py        # DRF serializers
│   │   │   ├── views.py              # API views (ViewSet)
│   │   │   ├── urls.py               # URL маршруты
│   │   │   ├── admin.py              # Django admin
│   │   │   ├── services.py           # Бизнес-логика
│   │   │   └── tests.py              # Тесты
│   │   │
│   │   ├── orders/                   # Заказы
│   │   │   ├── __init__.py
│   │   │   ├── models.py
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   ├── urls.py
│   │   │   ├── admin.py
│   │   │   ├── services.py
│   │   │   └── tests.py
│   │   │
│   │   └── telegram/                 # Telegram интеграция
│   │       ├── __init__.py
│   │       ├── models.py             # TelegramUser, TelegramSession
│   │       ├── serializers.py
│   │       ├── views.py              # Webhook для бота
│   │       ├── urls.py
│   │       ├── utils.py              # Верификация Telegram данных
│   │       └── tests.py
│   │
│   ├── config/                       # Настройки Django
│   │   ├── __init__.py
│   │   ├── settings/
│   │   │   ├── __init__.py
│   │   │   ├── base.py              # Базовые настройки
│   │   │   ├── development.py       # Для разработки
│   │   │   └── production.py        # Для продакшена
│   │   ├── urls.py                   # Главный urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   │
│   ├── requirements.txt              # Python зависимости
│   ├── Dockerfile
│   ├── .env.example
│   └── manage.py
│
├── telegram_bot/                     # Telegram бот
│   ├── handlers/
│   │   ├── __init__.py
│   │   ├── commands.py              # Обработка команд (/start, /help)
│   │   ├── messages.py              # Обработка текстовых сообщений
│   │   ├── callbacks.py             # Обработка callback_query
│   │   └── webapp.py                # Обработка Web App кнопок
│   │
│   ├── keyboards/
│   │   ├── __init__.py
│   │   ├── inline.py                # Inline клавиатуры
│   │   └── reply.py                 # Reply клавиатуры
│   │
│   ├── middleware/
│   │   ├── __init__.py
│   │   ├── auth.py                  # Проверка пользователя
│   │   └── logging.py               # Логирование
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── api_client.py            # Клиент для Django REST API
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   └── helpers.py               # Вспомогательные функции
│   │
│   ├── config.py                     # Конфигурация бота
│   ├── main.py                       # Точка входа
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
│
├── telegram_webapp/                  # Telegram Web App (Frontend)
│   ├── public/
│   │   ├── index.html
│   │   └── favicon.ico
│   │
│   ├── src/
│   │   ├── components/
│   │   │   ├── common/              # Общие компоненты
│   │   │   │   ├── Button.jsx
│   │   │   │   ├── Input.jsx
│   │   │   │   └── Loading.jsx
│   │   │   └── features/           # Компоненты фич
│   │   │       ├── OrderCard.jsx
│   │   │       └── ProductList.jsx
│   │   │
│   │   ├── pages/
│   │   │   ├── HomePage.jsx
│   │   │   ├── OrderPage.jsx
│   │   │   └── ProfilePage.jsx
│   │   │
│   │   ├── services/
│   │   │   ├── api.js               # API клиент для Django
│   │   │   └── telegram.js          # Telegram Web App SDK
│   │   │
│   │   ├── hooks/
│   │   │   └── useTelegram.js       # React hook для Telegram
│   │   │
│   │   ├── utils/
│   │   │   ├── auth.js              # Работа с аутентификацией
│   │   │   └── constants.js         # Константы
│   │   │
│   │   ├── styles/
│   │   │   └── global.css
│   │   │
│   │   ├── App.jsx
│   │   └── index.js
│   │
│   ├── package.json
│   ├── vite.config.js               # или webpack.config.js
│   ├── Dockerfile
│   └── .env.example
│
├── shared/                           # Общий код (опционально)
│   ├── models/                      # Общие модели данных (TypeScript типы)
│   └── utils/                       # Общие утилиты
│
├── docker-compose.yml                # Оркестрация всех сервисов
├── docker-compose.dev.yml            # Для разработки
├── docker-compose.prod.yml           # Для продакшена
├── .env.example                      # Пример переменных окружения
├── .gitignore
├── README.md
└── ARCHITECTURE.md                   # Документация по архитектуре
```

## Примеры ключевых файлов

### Backend: config/settings/base.py
```python
"""
Базовые настройки Django
"""
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent

SECRET_KEY = os.getenv('SECRET_KEY')
DEBUG = os.getenv('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '').split(',')

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    'apps.core',
    'apps.users',
    'apps.orders',
    'apps.telegram',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME'),
        'USER': os.getenv('DB_USER'),
        'PASSWORD': os.getenv('DB_PASSWORD'),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
    }
}

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_PAGINATION_CLASS': 'apps.core.pagination.StandardResultsSetPagination',
    'PAGE_SIZE': 20,
}

CORS_ALLOWED_ORIGINS = [
    "https://web.telegram.org",  # Telegram Web App
    "http://localhost:3000",     # Локальная разработка
]

TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_WEBAPP_SECRET = os.getenv('TELEGRAM_WEBAPP_SECRET')
```

### Telegram Bot: main.py
```python
"""
Точка входа для Telegram бота
"""
import asyncio
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler
from config import BOT_TOKEN, API_BASE_URL
from handlers import commands, messages, callbacks, webapp
from middleware.auth import AuthMiddleware

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

def main():
    """Запуск бота"""
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Middleware
    application.add_handler(AuthMiddleware())
    
    # Handlers
    application.add_handler(CommandHandler("start", commands.start))
    application.add_handler(CommandHandler("help", commands.help_command))
    application.add_handler(MessageHandler(filters.TEXT, messages.handle_message))
    application.add_handler(CallbackQueryHandler(callbacks.handle_callback))
    application.add_handler(webapp.handle_webapp)
    
    # Запуск
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
```

### Telegram Web App: src/hooks/useTelegram.js
```javascript
import { useEffect, useState } from 'react';

/**
 * React hook для работы с Telegram Web App API
 */
export const useTelegram = () => {
  const [tg, setTg] = useState(null);
  const [user, setUser] = useState(null);
  const [ready, setReady] = useState(false);

  useEffect(() => {
    const telegram = window.Telegram?.WebApp;
    if (telegram) {
      telegram.ready();
      telegram.expand();
      setTg(telegram);
      setUser(telegram.initDataUnsafe?.user);
      setReady(true);
    }
  }, []);

  return {
    tg,
    user,
    ready,
    close: () => tg?.close(),
    showAlert: (message) => tg?.showAlert(message),
    showConfirm: (message) => tg?.showConfirm(message),
    showPopup: (params) => tg?.showPopup(params),
    openLink: (url) => tg?.openLink(url),
    openTelegramLink: (url) => tg?.openTelegramLink(url),
    sendData: (data) => tg?.sendData(JSON.stringify(data)),
    ready: () => tg?.ready(),
    expand: () => tg?.expand(),
    version: tg?.version,
    platform: tg?.platform,
  };
};
```

### Docker Compose: docker-compose.yml
```yaml
version: '3.8'

services:
  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: ${DB_NAME}
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${DB_USER}"]
      interval: 10s
      timeout: 5s
      retries: 5

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    command: python manage.py runserver 0.0.0.0:8000
    volumes:
      - ./backend:/app
    ports:
      - "8000:8000"
    depends_on:
      db:
        condition: service_healthy
    environment:
      - DATABASE_URL=postgresql://${DB_USER}:${DB_PASSWORD}@db:5432/${DB_NAME}
      - SECRET_KEY=${SECRET_KEY}
      - TELEGRAM_BOT_TOKEN=${TELEGRAM_BOT_TOKEN}
    env_file:
      - .env

  telegram_bot:
    build:
      context: ./telegram_bot
      dockerfile: Dockerfile
    volumes:
      - ./telegram_bot:/app
    depends_on:
      - backend
    environment:
      - BOT_TOKEN=${TELEGRAM_BOT_TOKEN}
      - API_BASE_URL=http://backend:8000/api/v1
    env_file:
      - .env

  telegram_webapp:
    build:
      context: ./telegram_webapp
      dockerfile: Dockerfile
    command: npm run dev
    volumes:
      - ./telegram_webapp:/app
      - /app/node_modules
    ports:
      - "3000:3000"
    environment:
      - VITE_API_BASE_URL=http://localhost:8000/api/v1
    env_file:
      - .env

volumes:
  postgres_data:
```

## Рекомендации по организации

1. **Монорепозиторий vs Мультирепозиторий**
   - Для небольших проектов: монорепозиторий
   - Для больших проектов: отдельные репозитории с общими библиотеками

2. **Общие типы и модели**
   - Используйте TypeScript для Web App и type hints для Python
   - Создайте shared папку для общих типов (если используете монорепозиторий)

3. **Версионирование API**
   - Используйте `/api/v1/` для первой версии
   - При изменении API создавайте `/api/v2/`

4. **Логирование**
   - Используйте структурированное логирование (JSON)
   - Настройте централизованный сбор логов (ELK, Loki)

5. **Мониторинг**
   - Настройте health checks для всех сервисов
   - Используйте Prometheus для метрик
   - Настройте алерты
