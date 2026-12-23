from fastapi import FastAPI

app = FastAPI(title="CloudTasks", version="0.2.0")


@app.get("/")
def root():
    return {"service": app.title, "version": app.version}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/about")
def about():
    return {
        "service": app.title,
        "purpose": "Учебный сервис управления задачами",
        "stage": "Первое серверное приложение",
    }


@app.get("/info")
def info():
    return {
        "project": app.title,
        "author": "babiesfly",
        "lesson": 4,
        "description": "Сервис для управления задачами",
    }
