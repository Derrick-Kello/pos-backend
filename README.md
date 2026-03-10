# POS System Backend API

A comprehensive Point of Sale (POS) system backend built with FastAPI, SQLAlchemy, and SQLite.

## Features

### 1. Authentication & User Management
- User registration with role-based access (Admin, Manager, Cashier)
- Login with JWT token authentication
- Password hashing with bcrypt

### 2. Product Management
- Add, update, delete products
- Search products by name or category
- Barcode-based product lookup
- Product categorization and pricing

### 3. Inventory Management
- Real-time stock tracking
- Automatic stock deduction after sales
- Low stock alerts
- Inventory adjustments

### 4. Customer Management
- Customer registration
- Purchase history tracking
- Loyalty points system

### 5. Sales Processing
- Create sales transactions
- Add multiple items to cart
- Apply discounts and taxes
- Multiple payment methods (Cash, Mobile Money, Card)
- Automatic inventory updates

### 6. Payment Processing
- Support for multiple payment methods
- Change calculation
- Payment record storage

### 7. Receipt Generation
- Detailed receipt with all transaction information
- Store name, transaction ID, date/time
- Itemized list with prices
- Payment method and change given

### 8. Reporting & Analytics
- Daily sales reports
- Product performance reports
- Cashier performance reports
- Inventory status reports

## Installation

### Option 1: Docker (Recommended)

1. Start with Docker Compose:
```bash
docker-compose up -d
```

2. Initialize the database:
```bash
docker-compose exec api python init_db.py
```

3. Access the API at `http://localhost:8000`

For detailed Docker instructions, see [DOCKER_SETUP.md](DOCKER_SETUP.md)

### Option 2: Local Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your database credentials
```

3. Initialize the database:
```bash
python init_db.py
```

4. Run the server:
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Database Schema

### Tables:
- **users**: User accounts with roles
- **products**: Product catalog
- **customers**: Customer information
- **sales**: Sales transactions
- **sales_items**: Individual items in each sale
- **inventory**: Stock levels
- **payments**: Payment records

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get token
- `GET /users` - Get all users

### Products
- `POST /products` - Create product
- `GET /products` - List all products
- `GET /products/{id}` - Get product by ID
- `GET /products/barcode/{barcode}` - Get product by barcode
- `PUT /products/{id}` - Update product
- `DELETE /products/{id}` - Delete product
- `GET /products/search/{query}` - Search products

### Customers
- `POST /customers` - Register customer
- `GET /customers` - List all customers
- `GET /customers/{id}` - Get customer by ID
- `GET /customers/{id}/history` - Get purchase history

### Inventory
- `GET /inventory` - Get all inventory
- `GET /inventory/low-stock` - Get low stock items
- `PUT /inventory/{product_id}` - Update inventory

### Sales
- `POST /sales` - Create new sale
- `GET /sales` - List all sales
- `GET /sales/{id}` - Get sale by ID
- `GET /sales/{id}/receipt` - Generate receipt

### Reports
- `GET /reports/daily-sales?date=YYYY-MM-DD` - Daily sales report
- `GET /reports/product-performance` - Product performance
- `GET /reports/cashier-performance` - Cashier performance
- `GET /reports/inventory-status` - Inventory status

## Example Usage

### 1. Register a user:
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "email": "admin@pos.com",
    "password": "admin123",
    "role": "admin"
  }'
```

### 2. Login:
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

### 3. Add a product:
```bash
curl -X POST "http://localhost:8000/products" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "category": "Electronics",
    "price": 50000,
    "quantity": 10,
    "barcode": "LAP001",
    "description": "Dell Laptop",
    "supplier": "Dell Inc"
  }'
```

### 4. Create a sale:
```bash
curl -X POST "http://localhost:8000/sales" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {"product_id": 1, "quantity": 2}
    ],
    "discount": 0,
    "tax": 500,
    "payment_method": "cash",
    "amount_paid": 100500
  }'
```

## Architecture

### Three-Tier Architecture:

1. **Presentation Layer** (Frontend - Not included)
   - Cashier screen
   - Admin dashboard
   - Product search interface
   - Checkout page

2. **Application Layer** (This Backend API)
   - Sales processing
   - Inventory control
   - Payment handling
   - Report generation

3. **Data Layer** (SQLite Database)
   - Product storage
   - Sales transactions
   - Customer records
   - Inventory data

## Security Features

- Password hashing with bcrypt
- JWT token authentication
- Role-based access control
- SQL injection prevention (SQLAlchemy ORM)

## Technologies Used

- **FastAPI**: Modern web framework
- **SQLAlchemy**: ORM for database operations
- **PostgreSQL**: Production-ready database (Docker)
- **SQLite**: Lightweight database (Local development)
- **Pydantic**: Data validation
- **Passlib**: Password hashing
- **Python-Jose**: JWT token handling
- **Docker**: Containerization
- **Nginx**: Reverse proxy (Production)

## Future Enhancements

- Hardware integration (barcode scanners, receipt printers)
- Advanced analytics and dashboards
- Multi-store support
- Email notifications
- Backup and restore functionality
- Export reports to PDF/Excel
