# Phone-Address Service

Микросервис для хранения и управления связками "телефон-адрес".
Использует Redis в качестве быстрого хранилища данных.

## Стек

- Python 3.11
- FastAPI
- Redis
- Docker

## Быстрый старт

### Через Docker (рекомендуется)

```bash
# клонируем репозиторий
git clone <repo-url>
cd phone-address-service

# запускаем
docker-compose up --build