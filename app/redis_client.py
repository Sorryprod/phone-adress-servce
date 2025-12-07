import redis
from typing import Optional

from app.config import settings


class RedisClient:
    """
    Обертка над redis клиентом.
    Сделал классом чтобы было проще тестировать и переиспользовать
    """
    
    def __init__(self):
        self._client = None
    
    def get_client(self) -> redis.Redis:
        """Ленивая инициализация клиента"""
        if self._client is None:
            self._client = redis.Redis(
                host=settings.redis_host,
                port=settings.redis_port,
                db=settings.redis_db,
                decode_responses=True  # чтобы получать строки а не байты
            )
        return self._client
    
    def _make_key(self, phone: str) -> str:
        """Формируем ключ для редиса"""
        return f"{settings.redis_key_prefix}{phone}"
    
    def get_address(self, phone: str) -> Optional[str]:
        """Получить адрес по телефону"""
        key = self._make_key(phone)
        return self.get_client().get(key)
    
    def set_address(self, phone: str, address: str) -> None:
        """Сохранить связку телефон-адрес"""
        key = self._make_key(phone)
        self.get_client().set(key, address)
    
    def exists(self, phone: str) -> bool:
        """Проверить существует ли запись"""
        key = self._make_key(phone)
        return self.get_client().exists(key) > 0
    
    def delete(self, phone: str) -> bool:
        """Удалить запись. Возвращает True если что-то удалили"""
        key = self._make_key(phone)
        result = self.get_client().delete(key)
        return result > 0
    
    def ping(self) -> bool:
        """Проверка соединения"""
        try:
            return self.get_client().ping()
        except redis.ConnectionError:
            return False


# глобальный инстанс
redis_client = RedisClient()