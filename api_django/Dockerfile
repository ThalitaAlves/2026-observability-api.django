FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copia só as dependências primeiro
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Depois copia o resto do projeto
COPY . .

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]