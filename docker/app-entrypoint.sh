#!/usr/bin/env bash
set -euo pipefail
until nc -z ${DB_HOST:-db} 5432; do
  echo "Waiting for PostgreSQL at ${DB_HOST:-db}:5432..."
  sleep 1
done
export DATABASE_URL="${DATABASE_URL:-postgresql+psycopg://${POSTGRES_USER:-app}:${POSTGRES_PASSWORD:-app}@${DB_HOST:-db}:5432/${POSTGRES_DB:-qa_db}}"
alembic upgrade head
exec uvicorn src.main:app --host "${APP_HOST:-0.0.0.0}" --port "${APP_PORT:-8000}"
