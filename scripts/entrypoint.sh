#!/bin/bash

set -e

echo "Starting entrypoint script..."
echo "Running Alembic migrations..."
alembic upgrade head

echo "Migrations completed!"

# Start the application
echo "Starting FastAPI application..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload