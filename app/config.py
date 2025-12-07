from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Конфигурация приложения.
    Значения подтягиваются из переменных окружения или .env файла
    """
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_db: int = 0
    
    # префикс для ключей в редисе, чтобы не мешать другим данным
    redis_key_prefix: str = "phone:"
    
    class Config:
        env_file = ".env"


settings = Settings()