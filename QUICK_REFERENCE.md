# POS System - Quick Reference Card

## ✅ System Status

**Containers Running:**
- ✅ PostgreSQL: Port 5433 (localhost) / 5432 (internal)
- ✅ API: Port 8000

**Database:**
- Name: pos_database
- User: postgres
- Password: password
- Connection: `postgresql://postgres:password@localhost:5433/pos_database`

## 🔑 Default Login Credentials

| Role    | Username | Password    |
|---------|----------|-------------|
| Admin   | admin    | admin123    |
| Manager | manager  | manager123  |
| Cashier | cashier  | cashier123  |

## 🌐 Access Points

- **API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🚀 Common Commands

### Docker Operations
```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Restart
docker-compose restart

# Status
docker-compose ps
```

### Database Operations
```bash
# Initialize database
docker-compose exec api python init_db.py

# Connect to database
docker-compose exec postgres psql -U postgres -d pos_database

# Backup
docker-compose exec postgres pg_dump -U postgres pos_database > backup.sql

# Restore
docker-compose exec -T postgres psql -U postgres -d pos_database < backup.sql
```

### API Testing
```bash
# Test root endpoint
curl http://localhost:8000/

# Get all products
curl http://localhost:8000/products

# Login
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

## 📊 Sample API Calls

### Login
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

### Get Products
```bash
curl http://localhost:8000/products
```

### Search Products
```bash
curl http://localhost:8000/products/search/laptop
```

### Create Sale
```bash
curl -X POST http://localhost:8000/sales \
  -H "Content-Type: application/json" \
  -d '{
    "items": [{"product_id": 1, "quantity": 1}],
    "discount": 0,
    "tax": 100,
    "payment_method": "cash",
    "amount_paid": 51000
  }'
```

### Get Receipt
```bash
curl http://localhost:8000/sales/1/receipt
```

## 🛠️ Troubleshooting

### Check Container Status
```bash
docker-compose ps
```

### View Logs
```bash
# All logs
docker-compose logs -f

# API only
docker-compose logs -f api

# Database only
docker-compose logs -f postgres
```

### Restart Services
```bash
docker-compose restart
```

### Clean Restart
```bash
docker-compose down -v
docker-compose up -d
docker-compose exec api python init_db.py
```

## 📁 Important Files

- `docker-compose.yml` - Docker configuration
- `.env` - Environment variables
- `main.py` - API application
- `init_db.py` - Database initialization
- `requirements.txt` - Python dependencies

## 🔗 Documentation

- `README.md` - Full documentation
- `QUICKSTART.md` - Quick start guide
- `API_DOCUMENTATION.md` - API reference
- `DOCKER_SETUP.md` - Docker guide
- `PORT_CONFLICT_SOLUTION.md` - Port conflict fix

## 💡 Tips

1. Always check logs when troubleshooting
2. Use Swagger UI for interactive API testing
3. Backup database before major changes
4. Port 5433 is used to avoid conflicts with local PostgreSQL

## 🎯 Next Steps

1. ✅ Services are running
2. ✅ Database is initialized
3. ✅ Sample data is loaded
4. 👉 Visit http://localhost:8000/docs to explore the API
5. 👉 Start building your frontend application
