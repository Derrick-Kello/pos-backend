# Deployment Guide

This guide covers deploying the POS System API to various environments.

## Table of Contents
1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [Cloud Deployment](#cloud-deployment)
4. [Production Checklist](#production-checklist)

---

## Local Development

### Prerequisites
- Python 3.11+
- PostgreSQL 15+ (or use Docker)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd pos-system
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment:
```bash
cp .env.example .env
# Edit .env with your settings
```

5. Initialize database:
```bash
python init_db.py
```

6. Run development server:
```bash
uvicorn main:app --reload
```

---

## Docker Deployment

### Quick Start

```bash
# Run setup script
chmod +x scripts/setup.sh
./scripts/setup.sh
```

Or manually:

```bash
# Build and start
docker-compose up -d

# Initialize database
docker-compose exec api python init_db.py

# View logs
docker-compose logs -f
```

### Development Environment

```bash
# Start with PgAdmin
docker-compose -f docker-compose.dev.yml up -d

# Access:
# - API: http://localhost:8000
# - Docs: http://localhost:8000/docs
# - PgAdmin: http://localhost:5050
```

### Production Environment

```bash
# Create production .env file
cp .env.example .env
# Update with production credentials

# Start production stack
docker-compose -f docker-compose.prod.yml up -d
```

### Using Makefile

```bash
# Development
make dev

# Production
make prod

# Initialize database
make init-db

# View logs
make logs

# Backup database
make backup

# Clean everything
make clean
```

---

## Cloud Deployment

### AWS Deployment

#### Option 1: AWS ECS (Elastic Container Service)

1. **Build and push Docker image:**
```bash
# Login to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

# Build image
docker build -t pos-api .

# Tag image
docker tag pos-api:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/pos-api:latest

# Push image
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/pos-api:latest
```

2. **Set up RDS PostgreSQL:**
- Create RDS PostgreSQL instance
- Configure security groups
- Note connection details

3. **Create ECS Task Definition:**
```json
{
  "family": "pos-api",
  "containerDefinitions": [
    {
      "name": "pos-api",
      "image": "<account-id>.dkr.ecr.us-east-1.amazonaws.com/pos-api:latest",
      "portMappings": [
        {
          "containerPort": 8000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "DATABASE_URL",
          "value": "postgresql://user:pass@rds-endpoint:5432/pos_database"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/pos-api",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

4. **Create ECS Service with Load Balancer**

#### Option 2: AWS EC2

1. **Launch EC2 instance:**
- Ubuntu 22.04 LTS
- t3.medium or larger
- Configure security groups (ports 22, 80, 443)

2. **SSH into instance:**
```bash
ssh -i key.pem ubuntu@<ec2-ip>
```

3. **Install Docker:**
```bash
sudo apt update
sudo apt install -y docker.io docker-compose
sudo usermod -aG docker ubuntu
```

4. **Deploy application:**
```bash
git clone <repository-url>
cd pos-system
cp .env.example .env
# Edit .env with production settings
docker-compose -f docker-compose.prod.yml up -d
```

5. **Set up SSL with Let's Encrypt:**
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com
```

### Google Cloud Platform (GCP)

#### Cloud Run Deployment

1. **Build and push to GCR:**
```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/pos-api

gcloud run deploy pos-api \
  --image gcr.io/PROJECT_ID/pos-api \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars DATABASE_URL=postgresql://...
```

2. **Set up Cloud SQL:**
```bash
gcloud sql instances create pos-db \
  --database-version=POSTGRES_15 \
  --tier=db-f1-micro \
  --region=us-central1
```

### Azure Deployment

#### Azure Container Instances

1. **Create resource group:**
```bash
az group create --name pos-rg --location eastus
```

2. **Create PostgreSQL:**
```bash
az postgres flexible-server create \
  --resource-group pos-rg \
  --name pos-db \
  --location eastus \
  --admin-user posadmin \
  --admin-password <password> \
  --sku-name Standard_B1ms
```

3. **Deploy container:**
```bash
az container create \
  --resource-group pos-rg \
  --name pos-api \
  --image <registry>/pos-api:latest \
  --dns-name-label pos-api \
  --ports 8000 \
  --environment-variables \
    DATABASE_URL=postgresql://...
```

### DigitalOcean

#### App Platform

1. **Create app.yaml:**
```yaml
name: pos-system
services:
- name: api
  github:
    repo: <your-repo>
    branch: main
  dockerfile_path: Dockerfile
  http_port: 8000
  envs:
  - key: DATABASE_URL
    value: ${db.DATABASE_URL}
databases:
- name: db
  engine: PG
  version: "15"
```

2. **Deploy:**
```bash
doctl apps create --spec app.yaml
```

### Heroku

1. **Create app:**
```bash
heroku create pos-system-api
```

2. **Add PostgreSQL:**
```bash
heroku addons:create heroku-postgresql:hobby-dev
```

3. **Deploy:**
```bash
git push heroku main
```

4. **Initialize database:**
```bash
heroku run python init_db.py
```

---

## Production Checklist

### Security

- [ ] Change default SECRET_KEY
- [ ] Use strong database passwords
- [ ] Enable HTTPS/SSL
- [ ] Configure CORS properly
- [ ] Set up firewall rules
- [ ] Enable rate limiting
- [ ] Use environment variables for secrets
- [ ] Disable debug mode
- [ ] Set up authentication middleware
- [ ] Regular security updates

### Database

- [ ] Set up automated backups
- [ ] Configure connection pooling
- [ ] Enable query logging
- [ ] Set up replication (if needed)
- [ ] Monitor database performance
- [ ] Regular maintenance tasks
- [ ] Test backup restoration

### Monitoring

- [ ] Set up application logging
- [ ] Configure error tracking (Sentry)
- [ ] Monitor API performance
- [ ] Set up uptime monitoring
- [ ] Configure alerts
- [ ] Track resource usage
- [ ] Monitor database queries

### Performance

- [ ] Enable caching (Redis)
- [ ] Configure CDN for static files
- [ ] Optimize database queries
- [ ] Set up load balancing
- [ ] Configure auto-scaling
- [ ] Implement rate limiting
- [ ] Optimize Docker images

### Backup & Recovery

- [ ] Automated daily backups
- [ ] Off-site backup storage
- [ ] Test restoration process
- [ ] Document recovery procedures
- [ ] Keep transaction logs
- [ ] Version control for code

### Documentation

- [ ] API documentation up to date
- [ ] Deployment procedures documented
- [ ] Environment variables documented
- [ ] Troubleshooting guide
- [ ] Architecture diagrams
- [ ] Runbook for operations

---

## Environment Variables

### Required

```env
DATABASE_URL=postgresql://user:pass@host:5432/database
SECRET_KEY=your-secret-key-min-32-characters
```

### Optional

```env
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
CORS_ORIGINS=https://yourdomain.com
```

---

## SSL/TLS Configuration

### Let's Encrypt (Free)

```bash
# Install certbot
sudo apt install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal
sudo certbot renew --dry-run
```

### Custom Certificate

1. Place certificates in `nginx/ssl/`:
   - `cert.pem` (certificate)
   - `key.pem` (private key)

2. Update `nginx/nginx.conf` to use HTTPS

---

## Scaling

### Horizontal Scaling

```yaml
# docker-compose.prod.yml
services:
  api:
    deploy:
      replicas: 3
```

### Load Balancing

Use Nginx or cloud load balancers to distribute traffic across multiple API instances.

### Database Scaling

- Read replicas for read-heavy workloads
- Connection pooling (PgBouncer)
- Vertical scaling (increase resources)

---

## Monitoring Tools

### Recommended Tools

1. **Application Monitoring:**
   - New Relic
   - DataDog
   - Prometheus + Grafana

2. **Error Tracking:**
   - Sentry
   - Rollbar

3. **Uptime Monitoring:**
   - UptimeRobot
   - Pingdom

4. **Log Management:**
   - ELK Stack
   - Papertrail
   - CloudWatch

---

## Troubleshooting

### Common Issues

**Database connection failed:**
```bash
# Check database is running
docker-compose exec postgres pg_isready

# Check connection string
echo $DATABASE_URL

# Test connection
docker-compose exec api python -c "from database import engine; print(engine.connect())"
```

**API not responding:**
```bash
# Check logs
docker-compose logs api

# Check if container is running
docker-compose ps

# Restart service
docker-compose restart api
```

**Out of memory:**
```bash
# Check resource usage
docker stats

# Increase memory limits in docker-compose.yml
```

---

## Support

For issues or questions:
1. Check logs: `docker-compose logs -f`
2. Review documentation
3. Check GitHub issues
4. Contact support team
