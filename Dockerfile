FROM python:3.13-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python create_memory_db.py

CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port 8080"]