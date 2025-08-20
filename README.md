# Task Management API

Короткая инструкция.

## Быстрый старт (Docker)
```bash
cp .env.example .env
docker-compose up -d --build
docker-compose exec app alembic upgrade head
```
Открыть: http://localhost:8000 (Swagger: http://localhost:8000/docs)

## Локально (без Docker)
```bash
pip install -r requirements.txt
cp .env.example .env  # и обновите DATABASE_URL на localhost
alembic upgrade head
uvicorn app.main:app --reload
```

## Тесты
```bash
pytest -q
# или в Docker:
docker-compose exec app pytest -q
```
