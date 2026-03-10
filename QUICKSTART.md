# Quick Start Guide

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Initialize Database with Sample Data
```bash
python init_db.py
```

This will create:
- 3 users (admin, manager, cashier)
- 8 sample products
- 3 sample customers
- Inventory entries for all products

### 3. Start the Server
```bash
uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`

### 4. Access API Documentation
Open your browser and visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 5. Test the API (Optional)
In a new terminal:
```bash
python test_api.py
```

## Default Login Credentials

| Role    | Username | Password    |
|---------|----------|-------------|
| Admin   | admin    | admin123    |
| Manager | manager  | manager123  |
| Cashier | cashier  | cashier123  |

## Quick API Examples

### 1. Login
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### 2. Get All Products
```bash
curl "http://localhost:8000/products"
```

### 3. Search Products
```bash
curl "http://localhost:8000/products/search/Laptop"
```

### 4. Get Product by Barcode
```bash
curl "http://localhost:8000/products/barcode/LAP001"
```

### 5. Create a Sale
```bash
curl -X POST "http://localhost:8000/sales" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {"product_id": 1, "quantity": 1},
      {"product_id": 2, "quantity": 2}
    ],
    "discount": 0,
    "tax": 500,
    "payment_method": "cash",
    "amount_paid": 60000
  }'
```

### 6. Get Receipt
```bash
curl "http://localhost:8000/sales/1/receipt"
```

### 7. Check Low Stock Items
```bash
curl "http://localhost:8000/inventory/low-stock"
```

### 8. Daily Sales Report
```bash
curl "http://localhost:8000/reports/daily-sales?date=2026-03-10"
```

### 9. Product Performance Report
```bash
curl "http://localhost:8000/reports/product-performance"
```

## Common Operations

### Add a New Product
```bash
curl -X POST "http://localhost:8000/products" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "New Product",
    "category": "Electronics",
    "price": 1000,
    "quantity": 50,
    "barcode": "NEW001",
    "description": "Product description",
    "supplier": "Supplier Name"
  }'
```

### Register a Customer
```bash
curl -X POST "http://localhost:8000/customers" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Customer Name",
    "phone": "+256700000004",
    "email": "customer@example.com",
    "address": "Customer Address"
  }'
```

### Update Inventory
```bash
curl -X PUT "http://localhost:8000/inventory/1" \
  -H "Content-Type: application/json" \
  -d '{
    "quantity": 100,
    "low_stock_threshold": 15
  }'
```

## Project Structure

```
.
├── main.py              # Main FastAPI application with all endpoints
├── models.py            # Pydantic models for request/response validation
├── db_models.py         # SQLAlchemy database models
├── database.py          # Database configuration and session management
├── auth.py              # Authentication utilities (password hashing, JWT)
├── init_db.py           # Database initialization script
├── test_api.py          # API testing script
├── requirements.txt     # Python dependencies
├── README.md            # Full documentation
└── QUICKSTART.md        # This file
```

## Next Steps

1. Explore the API documentation at `/docs`
2. Test different endpoints using the Swagger UI
3. Create your own products, customers, and sales
4. Generate reports to see analytics
5. Integrate with a frontend application

## Troubleshooting

### Port Already in Use
If port 8000 is already in use, run on a different port:
```bash
uvicorn main:app --reload --port 8001
```

### Database Locked Error
If you get a database locked error, make sure only one instance of the server is running.

### Module Not Found
Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

## Support

For issues or questions, refer to the full README.md documentation.
