# Базовый образ: Python 3.13 (slim — меньше размер, но с apt)
FROM python:3.13-slim

# Системные зависимости для psycopg2 (PostgreSQL) и сборки пакетов
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Poetry не должен создавать venv внутри контейнера — ставим пакеты глобально
ENV POETRY_VIRTUALENVS_CREATE=false \
    POETRY_NO_INTERACTION=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Ставим Poetry
RUN pip install --no-cache-dir poetry==1.8.4

WORKDIR /app

# Сначала копируем только файлы зависимостей — для кэширования слоёв
COPY pyproject.toml poetry.lock ./

# Устанавливаем зависимости (без установки самого проекта как пакета)
RUN poetry install --no-root --no-ansi

# Теперь копируем весь код проекта
COPY . .

EXPOSE 8000

# Команда по умолчанию — запуск dev-сервера.
# В docker-compose.yml для celery worker/beat эта команда будет переопределена.
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]