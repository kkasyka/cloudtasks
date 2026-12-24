## HTTP-запросы в CloudTasks

Псевдоним — babiesfly  
[Репозиторий](https://github.com/kkasyka/cloudtasks)

## Проверки

| № | Запрос | Что получил | Вывод |
|---|---|---|---|
| 1 | `GET /lab/message` | `200`, `{"method":"GET","text":"hello"}` | Без параметра возвращается `hello`. |
| 2 | `GET /lab/message?text=babiesfly` | `200`, `{"method":"GET","text":"babiesfly"}` | Вернулся мой псевдоним из query. |
| 3 | GET с `--get --data-urlencode 'text=hello world'` | `200`, `{"method":"GET","text":"hello world"}` | `curl` закодировал пробел, а в ответе он сохранился. |
| 4 | `GET /lab/messages/7` | `200`, `{"method":"GET","message_id":7}` | ID взят из пути и вернулся числом. |
| 5 | `POST /lab/message` с `{"text":"hello"}` | `200`, `{"method":"POST","text":"hello","saved":false}` | Текст приняли, но не сохранили. |
| 6 | `PUT /lab/message` с `{"text":"updated"}` | `200`, `{"method":"PUT","text":"updated","saved":false}` | Вернулся новый текст без сохранения. |
| 7 | `DELETE /lab/message` | `200`. Тело ответа не попало в вывод. | Запрос прошёл. Сам по себе код `200` не подтверждает удаление. |
| 8 | `GET /missing` | `404`, `{"detail":"Not Found"}` | Такого пути нет. |
| 9 | `POST /health` | `405`, `{"detail":"Method Not Allowed"}`, `Allow: GET` | На этом пути разрешён GET. |
| 10 | `GET /lab/messages/abc` и `POST /lab/message` с `{}` | Оба вернули `422`. У GET в ошибке указан `path.message_id`. Тело ответа POST не попало в вывод. | `abc` не подходит для целочисленного ID. В `{}` нет обязательного поля `text`. |

## Как передаются данные

В `/lab/messages/7` число `7` — часть пути. В `/lab/message?text=babiesfly` текст передаётся после `?`. В POST и PUT текст идёт в теле запроса. Эти обработчики возвращают полученный текст без сохранения.

## Остановка и запуск

Остановил сервер через `Ctrl+C`. На запрос к `/health` получил `curl: (7) Couldn't connect to server`. Соединения не было, поэтому HTTP-кода тоже не было. При `404` сервер работает и отвечает, что такого пути нет.

После запуска `/lab/messages/7` снова вернул `200`, а `/lab/messages/abc` — `422`.

## Старые маршруты

Повторное сравнение `/`, `/health`, `/about` и `/info` с этапом 1 ещё нужно записать.

## Доказательства

[Скриншот 1](<Screenshot 2026-12-24 171046.png>)  
[Скриншот 2](<Screenshot 2026-12-24 171124.png>)  
[Скриншот 3](<Screenshot 2026-12-24 171603.png>)