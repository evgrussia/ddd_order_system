# Руководство по настройке проекта в Cursor

## Быстрый старт

### 1. Создание структуры проекта

```bash
# Создайте основную структуру
mkdir -p backend/apps/{core,users,orders,telegram}
mkdir -p telegram_bot/{handlers,keyboards,middleware,services}
mkdir -p telegram_webapp/src/{components,pages,services,hooks,utils}
```

### 2. Настройка Backend (Django)

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install django djangorestframework django-cors-headers psycopg2-binary python-dotenv
django-admin startproject config .
python manage.py startapp core apps/core
python manage.py startapp users apps/users
python manage.py startapp orders apps/orders
python manage.py startapp telegram apps/telegram
```

### 3. Настройка Telegram Bot

```bash
cd telegram_bot
python -m venv venv
source venv/bin/activate
pip install python-telegram-bot httpx python-dotenv
```

### 4. Настройка Telegram Web App

```bash
cd telegram_webapp
npm create vite@latest . -- --template react
npm install
npm install axios  # для API запросов
```

## Настройка Cursor для работы с проектом

### 1. Создание правил проекта

Создайте файл `.cursor/rules.md` (уже создан) с правилами разработки.

### 2. Настройка workspace

Создайте файл `.vscode/settings.json`:

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/backend/venv/bin/python",
  "python.analysis.extraPaths": [
    "${workspaceFolder}/backend"
  ],
  "files.exclude": {
    "**/__pycache__": true,
    "**/*.pyc": true,
    "**/venv": false,
    "**/node_modules": true
  },
  "editor.formatOnSave": true,
  "python.formatting.provider": "black",
  "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter"
  },
  "[javascript]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  },
  "[typescript]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  }
}
```

### 3. Настройка задач (Tasks)

Создайте файл `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Django: Run Server",
      "type": "shell",
      "command": "python manage.py runserver",
      "options": {
        "cwd": "${workspaceFolder}/backend"
      },
      "problemMatcher": []
    },
    {
      "label": "Django: Make Migrations",
      "type": "shell",
      "command": "python manage.py makemigrations",
      "options": {
        "cwd": "${workspaceFolder}/backend"
      }
    },
    {
      "label": "Django: Migrate",
      "type": "shell",
      "command": "python manage.py migrate",
      "options": {
        "cwd": "${workspaceFolder}/backend"
      }
    },
    {
      "label": "Telegram Bot: Run",
      "type": "shell",
      "command": "python main.py",
      "options": {
        "cwd": "${workspaceFolder}/telegram_bot"
      }
    },
    {
      "label": "Web App: Dev Server",
      "type": "shell",
      "command": "npm run dev",
      "options": {
        "cwd": "${workspaceFolder}/telegram_webapp"
      }
    },
    {
      "label": "Docker: Up",
      "type": "shell",
      "command": "docker-compose up -d",
      "options": {
        "cwd": "${workspaceFolder}"
      }
    },
    {
      "label": "Docker: Down",
      "type": "shell",
      "command": "docker-compose down",
      "options": {
        "cwd": "${workspaceFolder}"
      }
    }
  ]
}
```

### 4. Настройка запуска (Launch)

Создайте файл `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Django: Run Server",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/backend/manage.py",
      "args": ["runserver"],
      "django": true,
      "justMyCode": true,
      "env": {
        "DJANGO_SETTINGS_MODULE": "config.settings.development"
      }
    },
    {
      "name": "Telegram Bot: Run",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/telegram_bot/main.py",
      "console": "integratedTerminal",
      "justMyCode": true
    }
  ]
}
```

## Работа с Cursor AI

### 1. Использование правил проекта

Cursor автоматически читает `.cursor/rules.md` и использует эти правила при генерации кода.

### 2. Контекстные подсказки

- Открывайте файлы, с которыми работаете, чтобы Cursor понимал контекст
- Используйте комментарии в коде для уточнения требований
- Создавайте TODO комментарии для отслеживания задач

### 3. Рефакторинг

- Используйте Cursor для рефакторинга кода
- Просите Cursor объяснить изменения перед применением
- Проверяйте изменения в тестах

### 4. Генерация кода

Примеры запросов для Cursor:

```
"Создай Django модель User с полями email, username, telegram_id"
"Создай API endpoint для получения списка заказов пользователя"
"Создай handler для команды /start в Telegram боте"
"Создай React компонент для отображения списка продуктов"
"Добавь верификацию Telegram Web App данных в Django"
```

## Рекомендации по разработке

### 1. Порядок разработки

1. **Начните с Backend**
   - Создайте модели данных
   - Настройте API endpoints
   - Добавьте аутентификацию

2. **Добавьте Telegram интеграцию**
   - Создайте модели для Telegram пользователей
   - Добавьте верификацию данных
   - Настройте webhook

3. **Разработайте Telegram Bot**
   - Создайте handlers для команд
   - Интегрируйте с API
   - Добавьте клавиатуры

4. **Создайте Telegram Web App**
   - Настройте базовую структуру
   - Интегрируйте Telegram SDK
   - Подключите к API

### 2. Тестирование

- Пишите тесты параллельно с разработкой
- Используйте pytest для Python
- Используйте Jest для JavaScript/React

### 3. Версионирование

- Используйте Git для контроля версий
- Создавайте отдельные ветки для фич
- Используйте осмысленные commit messages

### 4. Документация

- Документируйте API endpoints
- Добавляйте docstrings к функциям
- Обновляйте README при изменении проекта

## Полезные команды

```bash
# Backend
cd backend
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

# Telegram Bot
cd telegram_bot
python main.py

# Web App
cd telegram_webapp
npm run dev
npm run build

# Docker
docker-compose up -d
docker-compose down
docker-compose logs -f backend
docker-compose exec backend python manage.py migrate
```

## Troubleshooting

### Проблема: Cursor не видит зависимости

Решение: Убедитесь, что виртуальные окружения активированы и зависимости установлены.

### Проблема: Docker контейнеры не запускаются

Решение: Проверьте `.env` файл и убедитесь, что все переменные окружения установлены.

### Проблема: CORS ошибки

Решение: Проверьте настройки CORS в Django settings и убедитесь, что origins правильно настроены.

### Проблема: Telegram Bot не отвечает

Решение: Проверьте токен бота и убедитесь, что бот запущен и подключен к API.
