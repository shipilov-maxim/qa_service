FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends build-essential curl netcat-traditional && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN chmod +x docker/app-entrypoint.sh
EXPOSE 8000
ENTRYPOINT ["bash", "/app/docker/app-entrypoint.sh"]
