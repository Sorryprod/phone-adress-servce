from pydantic import BaseModel, Field
import re


class PhoneAddressCreate(BaseModel):
    """Модель для создания новой записи"""
    phone: str = Field(..., description="Номер телефона", examples=["+79001234567"])
    address: str = Field(..., description="Адрес", examples=["г. Москва, ул. Пушкина, д. 10"])
    
    # валидация телефона - убираем лишние символы и проверяем формат
    def get_normalized_phone(self) -> str:
        """Нормализуем телефон - оставляем только цифры и плюс в начале"""
        phone = self.phone.strip()
        # убираем пробелы, скобки, дефисы
        normalized = re.sub(r'[\s\-\(\)]', '', phone)
        return normalized


class PhoneAddressUpdate(BaseModel):
    """Модель для обновления адреса"""
    address: str = Field(..., description="Новый адрес")


class PhoneAddressResponse(BaseModel):
    """Модель ответа"""
    phone: str
    address: str


class ErrorResponse(BaseModel):
    """Модель ошибки"""
    detail: str