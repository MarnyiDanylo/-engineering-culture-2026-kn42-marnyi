# Афіша подій

[![CI](https://github.com/MarnyiDanylo/engineering-culture-2026-kn42-marnyi/actions/workflows/ci.yml/badge.svg)](https://github.com/MarnyiDanylo/engineering-culture-2026-kn42-marnyi/actions/workflows/ci.yml)

## Призначення

Вебсервіс «Афіша подій» на FastAPI для публікації, перегляду, оновлення та відстеження статусів локальних подій: лекцій, воркшопів, студентських зустрічей і відкритих заходів. Проєкт призначений для організаторів заходів і відвідувачів, яким потрібен простий HTTP API зі списком подій (`new`, `in_progress`, `done`), фільтрацією за статусом, сортуванням за датою створення та текстовим зведенням (`/summary`). На поточному етапі дані зберігаються в пам'яті процесу.

## Вимоги

- **Локально:** Python 3.12 або новіший, `make`, `curl` (або Docker для запуску з релізного образу).
- **У браузері:** GitHub Codespaces (`Code → Codespaces → Create codespace on main`) із готовим Python, `make` та Docker.

## Запуск

### З релізного образу (однією командою)

```bash
docker run --rm -p 8000:8000 ghcr.io/marnyidanylo/engineering-culture-2026-kn42-marnyi:v0.1.0
```

### Локально

```bash
git clone https://github.com/MarnyiDanylo/engineering-culture-2026-kn42-marnyi.git
cd engineering-culture-2026-kn42-marnyi
cp .env.example .env
```

Впишіть у `.env` обов'язкову змінну `APP_ENV=local` (і за потреби `INTERNAL_API_KEY=...` для `/summary`), після чого запустіть сервіс:

```bash
make run
```

Перший запуск автоматично створить `.venv`, поставить залежності та підніме сервер на `http://127.0.0.1:8000` (Swagger UI — на `http://127.0.0.1:8000/docs`).

Перевірити, що сервіс живий (у другому терміналі):

```bash
curl http://127.0.0.1:8000/health
```

Очікувана відповідь: `{"status":"ok","version":"0.1.0"}`.

### Доступні ендпойнти

- `GET /health` — перевірка живості сервісу
- `GET /items` — список подій (підтримує `?status=new|in_progress|done` та `?sort=created_at|-created_at`)
- `POST /items` — створити подію (`title`, необов'язкові `description` до 2000 символів і `status`)
- `GET /items/{item_id}` — отримати подію за `id`
- `PATCH /items/{item_id}` — частково оновити подію
- `DELETE /items/{item_id}` — видалити подію
- `GET /summary` — текстове зведення подій (потрібен заголовок `X-Internal-Key`, що збігається з `INTERNAL_API_KEY`)

## Конфігурація

Налаштування зчитуються зі змінних оточення (`src/app/config.py`, `src/app/summary.py`). Локально значення зручно зберігати у `.env` (створеному з `.env.example`), який ігнорується в `.gitignore`.

| Змінна | За замовчуванням | Призначення |
| --- | --- | --- |
| `APP_ENV` | *обов'язкова* (немає) | Назва середовища виконання; без неї з релізу `v0.1.1` сервіс не стартує (наприклад, `local` або `production`) |
| `APP_NAME` | `Starter Service` | Назва сервісу у заголовку FastAPI та логах старту |
| `APP_HOST` | `127.0.0.1` | Мережева адреса сервера (`0.0.0.0` у Docker) |
| `APP_PORT` | `8000` | Порт HTTP-сервера |
| `APP_LOG_LEVEL` | `info` | Рівень логів `uvicorn` |
| `APP_RELOAD` | `0` (`1` у `make run`) | Автоперезавантаження при зміні коду |
| `INTERNAL_API_KEY` | порожньо | Ключ доступу до `GET /summary` (без нього ендпойнт повертає `503`) |

## Тести

Запуск автотестів і статичних перевірок:

```bash
make test
make lint
```

Очікуваний результат: усі тести `pytest` проходять (`passed`), а `ruff format --check .` і `ruff check .` завершуються без помилок.

## Документація

- Усі документи проєкту в репозиторії: [тека `docs/`](docs/)
- Сайт документації на GitHub Pages: https://marnyidanylo.github.io/engineering-culture-2026-kn42-marnyi/