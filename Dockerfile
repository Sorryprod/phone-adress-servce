FROM python:3.11-slim

WORKDIR /app

# сначала копируем только requirements чтобы кешировать слой с зависимостями
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# теперь копируем остальной код
COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]