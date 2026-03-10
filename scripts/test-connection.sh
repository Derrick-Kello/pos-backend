#!/bin/bash
# Test database connection

echo "Testing PostgreSQL connection..."

docker-compose exec postgres pg_isready -U postgres -d pos_database

if [ $? -eq 0 ]; then
    echo "✓ PostgreSQL is ready"
    
    echo ""
    echo "Testing API connection..."
    
    response=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/)
    
    if [ $response -eq 200 ]; then
        echo "✓ API is responding"
        echo ""
        echo "All systems operational!"
    else
        echo "✗ API is not responding (HTTP $response)"
    fi
else
    echo "✗ PostgreSQL is not ready"
fi
