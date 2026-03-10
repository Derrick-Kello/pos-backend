# Database Credentials Configuration

## Current Configuration

### PostgreSQL Database
- **Host**: localhost (local) / postgres (Docker)
- **Port**: 5432
- **Database**: pos_database
- **Username**: postgres
- **Password**: password

### Connection Strings

**Local Development:**
```
postgresql://postgres:password@localhost:5432/pos_database
```

**Docker (from API container):**
```
postgresql://postgres:password@postgres:5432/pos_database
```

**SQLite (fallback):**
```
sqlite:///./pos_system.db
```

## Configuration Files

### 1. `.env` (Local Development)
```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/pos_database
SECRET_KEY=your-secret-key-change-in-production
```

### 2. `docker-compose.yml` (Docker Development)
```yaml
postgres:
  environment:
    POSTGRES_USER: postgres
    POSTGRES_PASSWORD: password
    POSTGRES_DB: pos_database

api:
  environment:
    DATABASE_URL: postgresql://postgres:password@postgres:5432/pos_database
```

### 3. `docker-compose.dev.yml` (Docker Development with PgAdmin)
Same credentials as docker-compose.yml

### 4. `docker-compose.prod.yml` (Production)
Uses environment variables from `.env.prod`:
```yaml
postgres:
  environment:
    POSTGRES_USER: ${POSTGRES_USER}
    POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    POSTGRES_DB: ${POSTGRES_DB}
```

## Default Login Credentials (Application)

After running `init_db.py`, these users are created:

| Role    | Username | Password    | Email              |
|---------|----------|-------------|--------------------|
| Admin   | admin    | admin123    | admin@pos.com      |
| Manager | manager  | manager123  | manager@pos.com    |
| Cashier | cashier  | cashier123  | cashier@pos.com    |

## Changing Credentials

### Change Database Password

#### For Local PostgreSQL:
```bash
# Connect to PostgreSQL
psql -U postgres

# Change password
ALTER USER postgres WITH PASSWORD 'new_password';
```

#### For Docker:
1. Update `docker-compose.yml`:
```yaml
POSTGRES_PASSWORD: new_password
```

2. Update `.env`:
```env
DATABASE_URL=postgresql://postgres:new_password@localhost:5432/pos_database
```

3. Recreate containers:
```bash
docker-compose down -v
docker-compose up -d
```

### Change Application Secret Key

Generate a secure secret key:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Update in `.env`:
```env
SECRET_KEY=your-new-generated-secret-key
```

## Security Best Practices

### Development
- ✓ Use simple passwords for easy testing
- ✓ Keep credentials in `.env` file
- ✓ Never commit `.env` to version control

### Production
- ✗ Never use default passwords
- ✓ Use strong, randomly generated passwords
- ✓ Use environment variables or secrets management
- ✓ Enable SSL/TLS for database connections
- ✓ Restrict database access by IP
- ✓ Regular password rotation
- ✓ Use different credentials for each environment

## Connection Testing

### Test Local Connection
```bash
psql -U postgres -h localhost -d pos_database
# Enter password when prompted
```

### Test Docker Connection
```bash
docker-compose exec postgres psql -U postgres -d pos_database
```

### Test API Connection
```python
from database import engine
try:
    connection = engine.connect()
    print("✓ Database connection successful")
    connection.close()
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Troubleshooting

### Connection Refused
- Check if PostgreSQL is running
- Verify port 5432 is not blocked
- Check firewall settings

### Authentication Failed
- Verify username and password
- Check DATABASE_URL format
- Ensure database exists

### Permission Denied
- Grant necessary privileges:
```sql
GRANT ALL PRIVILEGES ON DATABASE pos_database TO postgres;
```

## Environment-Specific Setup

### Development
```bash
# Use .env file
cp .env.example .env
# Edit with development credentials
```

### Staging
```bash
# Use .env.staging file
cp .env.example .env.staging
# Edit with staging credentials
```

### Production
```bash
# Use .env.prod file
cp .env.prod.example .env.prod
# Edit with production credentials
# Use strong passwords!
```

## Quick Reference

### Connect to Database
```bash
# Local
psql -U postgres -h localhost -d pos_database

# Docker
docker-compose exec postgres psql -U postgres -d pos_database
```

### Backup Database
```bash
# Local
pg_dump -U postgres pos_database > backup.sql

# Docker
docker-compose exec postgres pg_dump -U postgres pos_database > backup.sql
```

### Restore Database
```bash
# Local
psql -U postgres -d pos_database < backup.sql

# Docker
docker-compose exec -T postgres psql -U postgres -d pos_database < backup.sql
```

### View All Tables
```bash
docker-compose exec postgres psql -U postgres -d pos_database -c "\dt"
```

### Check Connection
```bash
docker-compose exec postgres pg_isready -U postgres -d pos_database
```
