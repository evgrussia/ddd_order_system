# Быстрый старт: Django REST + Telegram Bot + Telegram Web App

## Архитектура в двух словах

```
┌─────────────────┐         ┌─────────────────┐
│  Telegram Bot   │────────▶│  Django REST    │
│   (Python)      │  HTTP   │     API         │
└─────────────────┘         └─────────────────┘
                                      ▲
                                      │ HTTP
                                      │
┌─────────────────┐                  │
│ Telegram Web App│──────────────────┘
│   (React/Vue)   │
└─────────────────┘
```

**Принцип**: Все компоненты взаимодействуют через единый Django REST API.

## Ключевые принципы

1. ✅ **Единая бизнес-логика** - только в Django Backend
2. ✅ **Разделение ответственности** - каждый компонент решает свою задачу
3. ✅ **REST API** - единая точка взаимодействия
4. ✅ **Аутентификация** - разные методы для разных клиентов

## Структура проекта

```
project/
├── backend/          # Django REST API (вся бизнес-логика)
├── telegram_bot/     # Telegram бот (клиент API)
├── telegram_webapp/  # Frontend (клиент API)
└── docker-compose.yml # Оркестрация
```

## Аутентификация

| Компонент | Метод аутентификации |
|-----------|---------------------|
| Django REST API | JWT токены |
| Telegram Bot | Telegram User ID |
| Telegram Web App | Telegram Web App Data (верификация) |

## Порядок разработки

1. **Backend (Django)** → Создайте API endpoints
2. **Telegram интеграция** → Добавьте верификацию Telegram данных
3. **Telegram Bot** → Создайте handlers, подключите к API
4. **Telegram Web App** → Создайте UI, подключите к API

## Быстрая команда для старта

```bash
# 1. Клонируйте/создайте проект
git clone <your-repo> my_project
cd my_project

# 2. Настройте переменные окружения
cp .env.example .env
# Отредактируйте .env файл

# 3. Запустите через Docker
docker-compose up -d

# 4. Примените миграции
docker-compose exec backend python manage.py migrate

# 5. Создайте суперпользователя
docker-compose exec backend python manage.py createsuperuser
```

## Полезные файлы

- `ARCHITECTURE.md` - Подробная архитектура проекта
- `PROJECT_STRUCTURE_EXAMPLE.md` - Пример структуры файлов
- `CURSOR_SETUP_GUIDE.md` - Настройка Cursor для разработки
- `.cursor/rules.md` - Правила разработки для Cursor AI

## Основные endpoints API

```
POST   /api/v1/auth/register      # Регистрация
POST   /api/v1/auth/login         # Вход (получение JWT)
GET    /api/v1/auth/me            # Текущий пользователь
GET    /api/v1/orders/            # Список заказов
POST   /api/v1/orders/            # Создание заказа
GET    /api/v1/products/          # Список продуктов
```

## Telegram Bot команды

```
/start - Начало работы с ботом
/help  - Справка
/orders - Мои заказы
```

## Telegram Web App

- Использует Telegram Web App SDK
- Верифицирует данные через Django Backend
- Работает как обычное веб-приложение внутри Telegram

## Важные моменты

⚠️ **Не дублируйте бизнес-логику** между компонентами  
⚠️ **Всегда верифицируйте** данные от Telegram  
⚠️ **Используйте переменные окружения** для секретов  
⚠️ **Версионируйте API** (`/api/v1/`, `/api/v2/`)  

## Следующие шаги

1. Прочитайте `ARCHITECTURE.md` для понимания деталей
2. Изучите `PROJECT_STRUCTURE_EXAMPLE.md` для примеров кода
3. Настройте Cursor по `CURSOR_SETUP_GUIDE.md`
4. Начните разработку с Backend

## Поддержка

При возникновении вопросов:
1. Проверьте документацию в файлах проекта
2. Изучите примеры в `PROJECT_STRUCTURE_EXAMPLE.md`
3. Используйте Cursor AI с правилами из `.cursor/rules.md`
