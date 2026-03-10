# Docker Setup Guide

This guide explains how to run the POS System API using Docker and Docker Compose with PostgreSQL.

## Prerequisites

- Docker installed ([Install Docker](https://docs.docker.com/get-docker/))
- Docker Compose installed ([Install Docker Compose](https://docs.docker.com/compose/install/))

## Quick Start

### 1. Start the Application

```bash
docker-compose up -d
```

This command will:
- Pull the PostgreSQL 15 Alpine image
- Build the FastAPI application image
- Create a PostgreSQL database container
- Create the API container
- Set up networking between containers
- Create a persistent volume for database data

### 2. Check Container Status

```bash
docker-compose ps
```

You should see both containers running:
```
NAME                COMMAND                  SERVICE             STATUS              PORTS
pos_api             "uvicorn main:app --…"   api                 running             0.0.0.0:8000->8000/tcp
pos_postgres        "docker-entrypoint.s…"   postgres            running             0.0.0.0:5432->5432/tcp
```

### 3. Initialize Database with Sample Data

```bash
docker-compose exec api python init_db.py
```

### 4. Access the API

- API: http://localhost:8000
- Swagger Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 5. Stop the Application

```bash
docker-compose down
```

To stop and remove volumes (delete all data):
```bash
docker-compose down -v
```

## Configuration

### Environment Variables

The application uses environment variables defined in `docker-compose.yml`:

**PostgreSQL:**
- `POSTGRES_USER`: postgres
- `POSTGRES_PASSWORD`: password
- `POSTGRES_DB`: pos_database

**API:**
- `DATABASE_URL`: postgresql://postgres:password@postgres:5432/pos_database
- `SECRET_KEY`: your-secret-key-change-in-production
- `ALGORITHM`: HS256
- `ACCESS_TOKEN_EXPIRE_MINUTES`: 30

### Customizing Configuration

1. Edit `docker-compose.yml` to change environment variables
2. Or create a `.env` file in the project root:

```env
POSTGRES_USER=your_user
POSTGRES_PASSWORD=your_password
POSTGRES_DB=your_database
SECRET_KEY=your-secret-key
```

Then update `docker-compose.yml` to use env_file:

```yaml
services:
  postgres:
    env_file:
      - .env
  api:
    env_file:
      - .env
```

## Docker Commands

### View Logs

```bash
# All services
docker-compose logs -f

# API only
docker-compose logs -f api

# PostgreSQL only
docker-compose logs -f postgres
```

### Execute Commands in Containers

```bash
# Access API container shell
docker-compose exec api bash

# Access PostgreSQL shell
docker-compose exec postgres psql -U postgres -d pos_database

# Run Python scripts
docker-compose exec api python init_db.py
docker-compose exec api python test_api.py
```

### Restart Services

```bash
# Restart all services
docker-compose restart

# Restart specific service
docker-compose restart api
docker-compose restart postgres
```

### Rebuild Containers

```bash
# Rebuild and restart
docker-compose up -d --build

# Force rebuild without cache
docker-compose build --no-cache
docker-compose up -d
```

## Database Management

### Connect to PostgreSQL

```bash
docker-compose exec postgres psql -U postgres -d pos_database
```

### Backup Database

```bash
docker-compose exec postgres pg_dump -U postgres pos_database > backup.sql
```

### Restore Database

```bash
docker-compose exec -T postgres psql -U postgres -d pos_database < backup.sql
```

### View Database Tables

```bash
docker-compose exec postgres psql -U postgres -d pos_database -c "\dt"
```

## Development Workflow

### Hot Reload

The API container is configured with `--reload` flag and volume mounting, so code changes are automatically reflected without rebuilding:

1. Edit your Python files
2. Save changes
3. The API will automatically reload

### Install New Dependencies

1. Add package to `requirements.txt`
2. Rebuild the container:
```bash
docker-compose up -d --build api
```

## Production Deployment

### Security Considerations

1. **Change Default Credentials**
   - Update PostgreSQL username and password
   - Generate a strong SECRET_KEY

2. **Use Environment Variables**
   - Never commit `.env` file to version control
   - Use Docker secrets or environment variable injection

3. **Remove Debug Mode**
   - Set `DEBUG=False`
   - Remove `--reload` flag from uvicorn command

4. **Use Production Server**
   Update the command in `docker-compose.yml`:
   ```yaml
   command: uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
   ```

5. **Add Reverse Proxy**
   - Use Nginx or Traefik for SSL/TLS
   - Add rate limiting
   - Configure CORS properly

### Production docker-compose.yml Example

```yaml
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    container_name: pos_postgres
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    networks:
      - pos_network
    restart: always

  api:
    build: .
    container_name: pos_api
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
    environment:
      DATABASE_URL: postgresql://${POSTGRES_USER}:${POSTGRES_PASSWORD}@postgres:5432/${POSTGRES_DB}
      SECRET_KEY: ${SECRET_KEY}
    depends_on:
      - postgres
    networks:
      - pos_network
    restart: always

  nginx:
    image: nginx:alpine
    container_name: pos_nginx
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - api
    networks:
      - pos_network
    restart: always

volumes:
  postgres_data:

networks:
  pos_network:
    driver: bridge
```

## Troubleshooting

### Container Won't Start

```bash
# Check logs
docker-compose logs

# Check if ports are already in use
lsof -i :8000
lsof -i :5432

# Remove old containers and volumes
docker-compose down -v
docker-compose up -d
```

### Database Connection Error

```bash
# Check if PostgreSQL is ready
docker-compose exec postgres pg_isready -U postgres

# Check database exists
docker-compose exec postgres psql -U postgres -l

# Restart PostgreSQL
docker-compose restart postgres
```

### API Can't Connect to Database

1. Check DATABASE_URL in docker-compose.yml
2. Ensure hostname is `postgres` (not `localhost`)
3. Wait for PostgreSQL health check to pass
4. Check network connectivity:
```bash
docker-compose exec api ping postgres
```

### Permission Errors

```bash
# Fix file permissions
sudo chown -R $USER:$USER .

# Or run with sudo
sudo docker-compose up -d
```

## Monitoring

### Resource Usage

```bash
# View resource usage
docker stats

# View specific container
docker stats pos_api pos_postgres
```

### Health Checks

```bash
# Check API health
curl http://localhost:8000/

# Check PostgreSQL health
docker-compose exec postgres pg_isready -U postgres
```

## Scaling

### Multiple API Instances

```yaml
services:
  api:
    build: .
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
    deploy:
      replicas: 3
    depends_on:
      - postgres
```

### Load Balancer

Add Nginx as a load balancer:

```yaml
services:
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - api
```

## Useful Commands Cheat Sheet

```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild and start
docker-compose up -d --build

# Execute command in container
docker-compose exec api python init_db.py

# Access container shell
docker-compose exec api bash

# Database backup
docker-compose exec postgres pg_dump -U postgres pos_database > backup.sql

# Database restore
docker-compose exec -T postgres psql -U postgres -d pos_database < backup.sql

# Remove everything including volumes
docker-compose down -v

# View running containers
docker-compose ps

# View resource usage
docker stats
```

## Next Steps

1. Initialize the database with sample data
2. Test the API endpoints using Swagger UI
3. Configure production settings
4. Set up automated backups
5. Add monitoring and logging
6. Deploy to cloud platform (AWS, Azure, GCP)
