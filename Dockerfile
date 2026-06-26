FROM python:3.12-slim

# Устанавливаем netcat (nc), чтобы скрипт мог проверять доступность порта базы данных
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    gcc \
    netcat-openbsd \
    libjpeg-dev \
    zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN pip install --upgrade pip
COPY requirements.txt /app/
RUN pip install -r requirements.txt

COPY . /app/

# Копируем и даем права на запуск entrypoint скрипту (актуально для Windows-разработчиков)
RUN chmod +x /app/entrypoint.sh

# Указываем entrypoint
ENTRYPOINT ["/bin/sh", "/app/entrypoint.sh"]