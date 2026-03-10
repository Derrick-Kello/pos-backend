#!/bin/bash
# Initial setup script

echo "POS System - Initial Setup"
echo "=========================="

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "✗ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "✗ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✓ Docker and Docker Compose are installed"

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created. Please update it with your credentials."
fi

# Create necessary directories
mkdir -p backups
mkdir -p logs
mkdir -p nginx/ssl

echo "✓ Directories created"

# Build and start containers
echo "Building Docker images..."
docker-compose build

echo "Starting containers..."
docker-compose up -d

# Wait for PostgreSQL to be ready
echo "Waiting for PostgreSQL to be ready..."
sleep 10

# Initialize database
echo "Initializing database with sample data..."
docker-compose exec api python init_db.py

echo ""
echo "=========================="
echo "✓ Setup complete!"
echo "=========================="
echo ""
echo "API: http://localhost:8000"
echo "Docs: http://localhost:8000/docs"
echo ""
echo "Default credentials:"
echo "  Admin:   username: admin    password: admin123"
echo "  Manager: username: manager  password: manager123"
echo "  Cashier: username: cashier  password: cashier123"
echo ""
echo "To view logs: docker-compose logs -f"
echo "To stop: docker-compose down"
