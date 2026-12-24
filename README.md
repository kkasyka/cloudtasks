# CloudTasks начальный проект

Это готовый проверочный сервер занятия №2. Создание собственного сервера предусмотрено занятием №4. Запускай команды из корня проекта.

## Структура проекта

- `app/main.py` — создаёт приложение FastAPI и подключает маршруты через `include_router`.
- `app/api/routes.py` — содержит обработчики `/`, `/health`, `/about` и `/info`.
- `docs/architecture.md` — описание архитектуры и план развития проекта. Рядом лежит [схема](docs/architecture.png).

## Запуск

Из корня проекта выполни:

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Во втором терминале проверь сервер:

```bash
curl http://127.0.0.1:8000/health
```

Ожидаемый ответ — `{"status":"ok"}`. В Codespaces открой порт `8000` через панель **Ports** и проверь `/`, `/health` и `/docs`. Ссылка из Ports нужна для проверки в Codespaces. URL постоянного развёртывания будет отдельным.

## Лабораторная работа по HTTP

В `http_lab.py` находятся учебные маршруты для GET, POST, PUT и DELETE. На них можно проверить параметры пути, query и JSON в теле запроса. Эти маршруты не сохраняют данные.

**GET с псевдонимом**

```bash
curl -i 'http://127.0.0.1:8000/lab/message?text=babiesfly'
```

**POST с текстом**

```bash
curl -i -X POST http://127.0.0.1:8000/lab/message \
  -H 'Content-Type: application/json' \
  --data '{"text":"hello"}'
```

## API задач

Через `/tasks` можно создавать, читать, заменять и удалять задачи. Чтобы увидеть только выполненные задачи, используй `/tasks?status=done`.

После запуска сервера создай задачу и проверь список во втором терминале:

```bash
curl -i -X POST http://127.0.0.1:8000/tasks \
  -H 'Content-Type: application/json' \
  --data '{"title":"Study API","description":"Complete practice 10","status":"new","priority":"normal"}'

curl -i http://127.0.0.1:8000/tasks
```

При создании сервер возвращает `201 Created` и сам присваивает задаче `id`. Задачи хранятся в памяти и пропадают после перезапуска сервера.

[Описание API задач](docs/api-tasks.md)