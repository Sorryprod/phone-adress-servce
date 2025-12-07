from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.routes import router
from app.redis_client import redis_client


app = FastAPI(
    title="Phone-Address Service",
    description="Микросервис для хранения связок телефон-адрес. Использует Redis как быстрое хранилище.",
    version="1.0.0"
)

# подключаем роуты
app.include_router(router)


@app.get("/", tags=["health"])
def root():
    """Корневой эндпоинт - просто для проверки что сервис жив"""
    return {"message": "Phone-Address Service", "status": "running"}


@app.get("/health", tags=["health"])
def health_check():
    """
    Проверка здоровья сервиса.
    Проверяем что Redis доступен.
    """
    redis_ok = redis_client.ping()
    
    if redis_ok:
        return {"status": "healthy", "redis": "connected"}
    else:
        return JSONResponse(
            status_code=503,
            content={"status": "unhealthy", "redis": "disconnected"}
        )


# для локального запуска
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)