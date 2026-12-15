FROM python:3.12-slim

WORKDIR /app

# Конфігурація передається через змінні оточення, а не через .env.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src \
    APP_HOST=0.0.0.0

# Залежності ставимо окремим шаром до коду для кешування при повторних збірках.
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/

# Процес не повинен працювати від root.
RUN useradd --create-home --uid 1000 app && chown -R app:app /app
USER app

EXPOSE 8000
CMD ["python", "-m", "app"]