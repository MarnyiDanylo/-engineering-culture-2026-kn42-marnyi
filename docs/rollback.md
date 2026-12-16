# Відкат v0.1.1 на v0.1.0

## Що сталось

О `00:33:35` було запущено нову версію `v0.1.1` тією самою командою, що й `v0.1.0`:

```sh
docker run --rm -p 8000:8000 ghcr.io/marnyidanylo/engineering-culture-2026-kn42-marnyi:v0.1.1
```

Контейнер одразу завершився з помилкою під час старту застосунку:

```text
Стартує Starter Service, оточення 
INFO:     Started server process [1]
INFO:     Waiting for application startup.
ERROR:    Traceback (most recent call last):
  File "/app/src/app/config.py", line 42, in lifespan
    raise RuntimeError(
RuntimeError: Змінна оточення APP_ENV не задана. Сервіс не стартує без неї: задайте APP_ENV в оточенні контейнера, наприклад APP_ENV=local.

ERROR:    Application startup failed. Exiting.
```

## Як зрозуміли

За рядком `RuntimeError: Змінна оточення APP_ENV не задана. Сервіс не стартує без неї` стало зрозуміло за 10 секунд, що реліз `v0.1.1` прибрав значення за замовчуванням для `APP_ENV`, а в команді запуску змінна не передавалася.

## Що зробили

Спершу повернули стабільну версію запуском попереднього тега `v0.1.0`:

```sh
docker run --rm -p 8000:8000 ghcr.io/marnyidanylo/engineering-culture-2026-kn42-marnyi:v0.1.0
curl http://127.0.0.1:8000/health
```

Сервіс відповів `200 OK` о `00:35:21` - час відкату від запуску `v0.1.1` до робочого `/health` на `v0.1.0` склав **2 хвилини**.

## Що далі

Для коректного запуску версії `v0.1.1` потрібно явно передавати `APP_ENV` в оточенні контейнера:

```sh
docker run --rm -p 8000:8000 -e APP_ENV=production ghcr.io/marnyidanylo/engineering-culture-2026-kn42-marnyi:v0.1.1
```

Перевірка `curl http://127.0.0.1:8000/health` повернула `{"status":"ok","version":"0.1.1"}`. У `README.md` наразі залишено команду запуску перевіреної версії `v0.1.0`, яка працює без додаткових змінних.

## Що зробили б інакше

Варто явно попереджати про ламаючі зміни конфігурації у release notes (`CHANGELOG.md`) та додавати у CI smoke-перевірку підняття контейнера без локального `.env`, щоб подібні падіння виявлялися ще до публікації тега.