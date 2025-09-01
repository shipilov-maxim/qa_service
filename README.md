# Q&A Service — FastAPI + PostgreSQL

Минималистичный сервис вопросов и ответов.

## Запуск
```bash
docker compose up --build
```
Откройте Swagger UI: http://localhost:8000/docs

## Запуск тестов
```bash
docker exec -it web sh -c "pytest -v"
```

## Примеры curl
Создать вопрос:
```bash
curl -X POST http://localhost:8000/questions/ -H "Content-Type: application/json" -d '{"text": "Что такое FastAPI?"}'
```
Получить список вопросов:
```bash
curl http://localhost:8000/questions/
```
Получить вопрос с ответами:
```bash
curl http://localhost:8000/questions/1
```
Добавить ответ:
```bash
curl -X POST http://localhost:8000/answers/questions/1/answers/ -H "Content-Type: application/json" -d '{"user_id": "user-123", "text": "Это современный Python-фреймворк."}'
```
Удалить вопрос:
```bash
curl -X DELETE http://localhost:8000/questions/1
```
Удалить ответ:
```bash
curl -X DELETE http://localhost:8000/answers/1
```
