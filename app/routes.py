from fastapi import APIRouter, HTTPException, status
from typing import Optional

from app.models import (
    PhoneAddressCreate, 
    PhoneAddressUpdate, 
    PhoneAddressResponse,
    ErrorResponse
)
from app.redis_client import redis_client


router = APIRouter(prefix="/api/v1", tags=["phone-address"])


@router.get(
    "/phones/{phone}",
    response_model=PhoneAddressResponse,
    responses={
        404: {"model": ErrorResponse, "description": "Телефон не найден"}
    },
    summary="Получить адрес по номеру телефона"
)
def get_address(phone: str):
    """
    Возвращает адрес, связанный с указанным номером телефона.
    
    Данные берутся из Redis по ключу phone.
    Можно использовать для быстрой проверки есть ли клиент в базе.
    """
    address = redis_client.get_address(phone)
    
    if address is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Телефон {phone} не найден"
        )
    
    return PhoneAddressResponse(phone=phone, address=address)


@router.post(
    "/phones",
    response_model=PhoneAddressResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        409: {"model": ErrorResponse, "description": "Телефон уже существует"}
    },
    summary="Создать новую связку телефон-адрес"
)
def create_phone_address(data: PhoneAddressCreate):
    """
    Создает новую запись телефон-адрес.
    
    Используется при регистрации нового клиента.
    Если телефон уже есть в базе - вернет 409 Conflict.
    
    Телефон нормализуется - убираются пробелы, скобки и дефисы.
    """
    phone = data.get_normalized_phone()
    
    # проверяем что такого телефона еще нет
    if redis_client.exists(phone):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Телефон {phone} уже зарегистрирован. Используйте PUT для обновления"
        )
    
    redis_client.set_address(phone, data.address)
    
    return PhoneAddressResponse(phone=phone, address=data.address)


@router.put(
    "/phones/{phone}",
    response_model=PhoneAddressResponse,
    responses={
        404: {"model": ErrorResponse, "description": "Телефон не найден"}
    },
    summary="Обновить адрес для телефона"
)
def update_address(phone: str, data: PhoneAddressUpdate):
    """
    Обновляет адрес для существующего номера телефона.
    
    Используется когда клиент переехал или сменил адрес доставки.
    Если телефона нет в базе - вернет 404.
    """
    # сначала проверим что запись существует
    if not redis_client.exists(phone):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Телефон {phone} не найден. Сначала создайте запись через POST"
        )
    
    redis_client.set_address(phone, data.address)
    
    return PhoneAddressResponse(phone=phone, address=data.address)


@router.delete(
    "/phones/{phone}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        404: {"model": ErrorResponse, "description": "Телефон не найден"}
    },
    summary="Удалить запись"
)
def delete_phone_address(phone: str):
    """
    Удаляет связку телефон-адрес из базы.
    
    Используется для удаления устаревших или ошибочных данных.
    """
    deleted = redis_client.delete(phone)
    
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Телефон {phone} не найден"
        )
    
    # при 204 тело ответа не возвращаем
    return None