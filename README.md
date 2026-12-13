# LMS_Project (Django + DRF + Celery)

Проект LMS (Learning Management System), полностью упакованный в Docker.

## 🛠️ Стек технологий
- **Python 3.13** / Django 6.1 / Django REST Framework
- **PostgreSQL 16** (база данных)
- **Redis 7** (брокер сообщений для Celery)
- **Celery** (worker и beat)
- **Docker & Docker Compose** (контейнеризация)

## 🚀 Инструкция по запуску

Для запуска проекта вам понадобятся только установленные **Docker** и **Docker Compose**.

1. **Клонируйте репозиторий** и перейдите в папку проекта:
   ```bash
   git clone <ссылка_на_репозиторий>
   cd LMS_Project

## 🚀 CI/CD и Деплой

Проект настроен для автоматического деплоя на удаленный сервер (Yandex Cloud).
При каждом пуше в ветку `main` (или `develop`) запускается пайплайн GitHub Actions (`.github/workflows/deploy.yml`), который выполняет:
1. **Lint** (проверка кода `flake8`).
2. **Test** (запуск тестов Django).
3. **Build & Push** (сборка Docker-образа и отправка в Docker Hub).
4. **Deploy** (подключение по SSH к серверу, скачивание образа и перезапуск контейнеров через `docker-compose`).

### Настройки на сервере:
- **Nginx** (порт 80) -> **Gunicorn** (порт 8000).
- Перезапуск контейнеров настроен через `restart: always`.
- Файрвол (UFW) открыт только для портов 22, 80, 443.

### Доступные адреса на сервере:
- IP сервера: `51.250.92.140`
- Админка: `http://51.250.92.140/admin/`
- Swagger: `http://51.250.92.140/swagger/`