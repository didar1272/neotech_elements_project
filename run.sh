#!/bin/bash

set -e

echo "=== SDS Chemical Inventory System Setup ==="
echo "Building and starting services..."

# Build and start services
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d

# Wait for services to be ready
echo "Waiting for services to start..."
sleep 5

# Check if API is running
echo "Checking API health..."
max_attempts=10
attempt=1

while [ $attempt -le $max_attempts ]; do
    if curl -s http://localhost:8000/health > /dev/null; then
        echo "✅ API is running successfully!"
        echo "🌐 API available at: http://localhost:8000"
        echo "📚 API documentation at: http://localhost:8000/docs"
        break
    else
        echo "Attempt $attempt/$max_attempts - API not ready yet..."
        sleep 2
        attempt=$((attempt + 1))
    fi
done

if [ $attempt -gt $max_attempts ]; then
    echo "❌ API failed to start properly"
    echo "Checking logs..."
    docker-compose logs api
    exit 1
fi

echo "=== Setup Complete ==="