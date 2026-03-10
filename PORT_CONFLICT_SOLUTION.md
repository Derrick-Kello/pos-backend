# Port 5432 Conflict Solution

## Problem
Port 5432 is already in use on your machine, likely by a local PostgreSQL installation.

## Solution Applied
Docker PostgreSQL now uses port **5433** instead of 5432.

## What Changed

### docker-compose.yml
```yaml
postgres:
  ports:
    - "5433:5432"  # Host:Container
```

### Connection Details

**From your local machine (outside Docker):**
```
postgresql://postgres:password@localhost:5433/pos_database
```

**From API container (inside Docker):**
```
postgresql://postgres:password@postgres:5432/pos_database
```
(No change needed - containers communicate internally)

## How to Use

### Start Docker Services
```bash
docker-compose down  # Stop any existing containers
docker-compose up -d # Start with new port
```

### Initialize Database
```bash
docker-compose exec api python init_db.py
```

### Connect from Local Machine
```bash
# Using psql
psql -U postgres -h localhost -p 5433 -d pos_database

# Using connection string
postgresql://postgres:password@localhost:5433/pos_database
```

## Alternative: Use Your Existing PostgreSQL

If you want to use your existing local PostgreSQL instead:

1. Create the database:
```bash
psql -U postgres -h localhost
CREATE DATABASE pos_database;
\q
```

2. Update .env:
```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/pos_database
```

3. Run without Docker PostgreSQL:
```bash
# Install dependencies locally
pip install -r requirements.txt

# Initialize database
python init_db.py

# Run API
uvicorn main:app --reload
```

## Check What's Using Port 5432
```bash
lsof -i :5432
```

## Summary

✅ Docker PostgreSQL: Port 5433
✅ API: Port 8000
✅ No conflicts!
