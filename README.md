# Telegram Bot + Supabase

Python Telegram-бот, который принимает ID или название товара и сохраняет запрос в Supabase.

## Стек

- Python
- python-telegram-bot
- Supabase
- python-dotenv

## 1) Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2) Настройка `.env`

Скопируй пример и заполни значения:

```bash
cp .env.example .env
```

Переменные:

- `TELEGRAM_BOT_TOKEN` — токен бота из BotFather
- `SUPABASE_URL` — URL проекта Supabase
- `SUPABASE_KEY` — ключ Supabase (anon/service_role)

## 3) Таблица в Supabase

Создай таблицу `products_queries` с полями:

- `id` (uuid, primary key, default: `gen_random_uuid()`)
- `query` (text, not null)
- `telegram_user_id` (bigint, not null)
- `telegram_username` (text, null)
- `created_at` (timestamptz, not null)

Пример SQL:

```sql
create extension if not exists pgcrypto;

create table if not exists public.products_queries (
  id uuid primary key default gen_random_uuid(),
  query text not null,
  telegram_user_id bigint not null,
  telegram_username text,
  created_at timestamptz not null default now()
);
```

## 4) Запуск

```bash
python -m bot.main
```

## Поведение

- `/start` — приветствие и инструкция
- Любой текст (ID или наименование товара) сохраняется в `products_queries`
# Galactica Items Parser (MVP)

Production-ready MVP на Python: Telegram-бот (aiogram v3) + парсер Amazon DE + Supabase + деплой на Vercel (webhook mode).

## Возможности
- `/start`, `/help`, `/check <query>`, `/track <query>`, `/list`, `/untrack <id>`
- Поиск по коду модели и по названию, с fallback-логикой
- Извлечение цены из выдачи Amazon DE и fallback на страницу товара
- Сохранение истории цен в Supabase (`price_snapshots`)
- Cron endpoint для обновления цен tracked items

## Структура
- `app/main.py` — FastAPI/ASGI entrypoint
- `app/bot/` — handlers/router/keyboards
- `app/services/` — search_service, amazon_provider, price_normalizer
- `app/db/` — models/repo
- `app/config.py` — env-конфиг
- `app/utils/` — retry/text normalize/validators
- `supabase/schema.sql` — SQL схема
- `scripts/set_webhook.py` — установка Telegram webhook
- `tests/` — базовые unit-тесты

## Переменные окружения
```env
TELEGRAM_BOT_TOKEN=
TELEGRAM_WEBHOOK_SECRET=
SUPABASE_URL=
SUPABASE_SERVICE_ROLE_KEY=
CRON_SECRET=
APP_BASE_URL=
```

## Локальный запуск
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Проверка:
- `GET http://localhost:8000/health`
- webhook endpoint: `POST /api/telegram/webhook`
- cron endpoint: `POST /api/cron/refresh-prices` с заголовком `x-cron-secret`

## Supabase: создание таблиц
1. Открой Supabase SQL Editor.
2. Выполни `supabase/schema.sql`.

## Деплой на Vercel
1. Импортируй репозиторий в Vercel.
2. Добавь env из списка выше.
3. Убедись, что `vercel.json` включен.
4. После деплоя установи webhook:
```bash
python scripts/set_webhook.py
```

`APP_BASE_URL` должен быть вида `https://<project>.vercel.app`.

## Cron
В `vercel.json` настроен cron:
- `*/30 * * * *` -> `/api/cron/refresh-prices`

Vercel должен передавать заголовок:
- `x-cron-secret: <CRON_SECRET>`

## Качество
```bash
ruff check .
black --check .
pytest -q
```
