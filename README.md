# CloudTasks начальный проект

Это готовый проверочный сервер занятия №2. Создание собственного сервера предусмотрено занятием №4. Запускать команды из корня проекта.

В другом терминале: `curl http://127.0.0.1:8000/health`. Ожидается `{"status":"ok"}`. В Codespaces открыть порт 8000 через панель Ports; проверить `/`, `/health`, `/docs`. URL Codespaces не является постоянным production-развёртыванием.

## Структура проекта

* `app/main.py` — создаёт объект приложения FastAPI и подключает маршруты (`include_router`).
* `app/api/routes.py` — содержит обработчики маршрутов (`/`, `/health`, `/about`, `/info`).
* `docs/architecture.md` — описание архитектуры проекта и план его развития (рядом лежит схема `docs/architecture.png`).

## Запуск

Из корня проекта:

```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

## Лабораторная работа по HTTP

В `http_lab.py` находятся учебные маршруты для GET, POST, PUT и DELETE. На них можно проверить параметры в пути, query и JSON в теле запроса. Данные не сохраняются.

Запусти сервер командой из раздела «Запуск». В другом терминале выполни два запроса.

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