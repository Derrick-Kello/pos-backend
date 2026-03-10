# POS System API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication

All authenticated endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <token>
```

---

## Endpoints

### Authentication

#### Register User
```http
POST /auth/register
```

**Request Body:**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "secure123",
  "role": "cashier"
}
```

**Response (200):**
```json
{
  "id": 1,
  "username": "john_doe",
  "email": "john@example.com",
  "role": "cashier",
  "created_at": "2026-03-10T10:30:00"
}
```

#### Login
```http
POST /auth/login
```

**Request Body:**
```json
{
  "username": "admin",
  "password": "admin123"
}
```

**Response (200):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "role": "admin"
}
```

---

### Products

#### Create Product
```http
POST /products
```

**Request Body:**
```json
{
  "name": "Laptop",
  "category": "Electronics",
  "price": 50000,
  "quantity": 10,
  "barcode": "LAP001",
  "description": "Dell Laptop 15 inch",
  "supplier": "Dell Inc"
}
```

**Response (200):**
```json
{
  "id": 1,
  "name": "Laptop",
  "category": "Electronics",
  "price": 50000,
  "quantity": 10,
  "barcode": "LAP001",
  "description": "Dell Laptop 15 inch",
  "supplier": "Dell Inc",
  "created_at": "2026-03-10T10:30:00"
}
```

#### Get All Products
```http
GET /products?skip=0&limit=100
```

**Response (200):**
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "category": "Electronics",
    "price": 50000,
    "quantity": 10,
    "barcode": "LAP001",
    "description": "Dell Laptop 15 inch",
    "supplier": "Dell Inc",
    "created_at": "2026-03-10T10:30:00"
  }
]
```

#### Get Product by ID
```http
GET /products/{product_id}
```

#### Get Product by Barcode
```http
GET /products/barcode/{barcode}
```

**Example:**
```http
GET /products/barcode/LAP001
```

#### Update Product
```http
PUT /products/{product_id}
```

**Request Body (all fields optional):**
```json
{
  "name": "Updated Laptop",
  "price": 45000,
  "quantity": 15
}
```

#### Delete Product
```http
DELETE /products/{product_id}
```

**Response (200):**
```json
{
  "message": "Product deleted successfully"
}
```

#### Search Products
```http
GET /products/search/{query}
```

**Example:**
```http
GET /products/search/laptop
```

---

### Customers

#### Register Customer
```http
POST /customers
```

**Request Body:**
```json
{
  "name": "John Doe",
  "phone": "+256700000001",
  "email": "john@example.com",
  "address": "Kampala, Uganda"
}
```

**Response (200):**
```json
{
  "id": 1,
  "name": "John Doe",
  "phone": "+256700000001",
  "email": "john@example.com",
  "address": "Kampala, Uganda",
  "loyalty_points": 0,
  "created_at": "2026-03-10T10:30:00"
}
```

#### Get All Customers
```http
GET /customers
```

#### Get Customer by ID
```http
GET /customers/{customer_id}
```

#### Get Customer Purchase History
```http
GET /customers/{customer_id}/history
```

**Response (200):**
```json
[
  {
    "id": 1,
    "date": "2026-03-10T10:30:00",
    "user_id": 1,
    "customer_id": 1,
    "total_amount": 51600,
    "discount": 0,
    "tax": 500,
    "payment_method": "cash",
    "sales_items": [...]
  }
]
```

---

### Inventory

#### Get All Inventory
```http
GET /inventory
```

**Response (200):**
```json
[
  {
    "id": 1,
    "product_id": 1,
    "quantity": 10,
    "low_stock_threshold": 10,
    "last_updated": "2026-03-10T10:30:00"
  }
]
```

#### Get Low Stock Items
```http
GET /inventory/low-stock
```

**Response (200):**
```json
[
  {
    "id": 1,
    "product_id": 1,
    "quantity": 5,
    "low_stock_threshold": 10,
    "last_updated": "2026-03-10T10:30:00"
  }
]
```

#### Update Inventory
```http
PUT /inventory/{product_id}
```

**Request Body:**
```json
{
  "quantity": 100,
  "low_stock_threshold": 15
}
```

---

### Sales

#### Create Sale
```http
POST /sales
```

**Request Body:**
```json
{
  "customer_id": 1,
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    },
    {
      "product_id": 2,
      "quantity": 1
    }
  ],
  "discount": 1000,
  "tax": 500,
  "payment_method": "cash",
  "amount_paid": 100000
}
```

**Response (200):**
```json
{
  "id": 1,
  "date": "2026-03-10T10:30:00",
  "user_id": 1,
  "customer_id": 1,
  "total_amount": 99500,
  "discount": 1000,
  "tax": 500,
  "payment_method": "cash",
  "sales_items": [
    {
      "id": 1,
      "product_id": 1,
      "quantity": 2,
      "price": 50000
    }
  ]
}
```

#### Get All Sales
```http
GET /sales?skip=0&limit=100
```

#### Get Sale by ID
```http
GET /sales/{sale_id}
```

#### Get Receipt
```http
GET /sales/{sale_id}/receipt
```

**Response (200):**
```json
{
  "store_name": "POS System",
  "transaction_id": 1,
  "date": "2026-03-10 10:30:00",
  "cashier": "admin",
  "items": [
    {
      "product_name": "Laptop",
      "quantity": 2,
      "price": 50000,
      "total": 100000
    }
  ],
  "subtotal": 100000,
  "discount": 1000,
  "tax": 500,
  "total": 99500,
  "payment_method": "cash",
  "amount_paid": 100000,
  "change": 500
}
```

---

### Reports

#### Daily Sales Report
```http
GET /reports/daily-sales?date=2026-03-10
```

**Response (200):**
```json
{
  "date": "2026-03-10",
  "total_sales": 150000,
  "total_transactions": 5,
  "sales": [...]
}
```

#### Product Performance Report
```http
GET /reports/product-performance
```

**Response (200):**
```json
[
  {
    "product_id": 1,
    "product_name": "Laptop",
    "quantity_sold": 10,
    "total_revenue": 500000
  }
]
```

#### Cashier Performance Report
```http
GET /reports/cashier-performance
```

**Response (200):**
```json
[
  {
    "user_id": 1,
    "username": "admin",
    "total_transactions": 25,
    "total_sales": 1250000
  }
]
```

#### Inventory Status Report
```http
GET /reports/inventory-status
```

**Response (200):**
```json
[
  {
    "product_id": 1,
    "product_name": "Laptop",
    "quantity": 5,
    "low_stock_threshold": 10,
    "status": "Low Stock"
  },
  {
    "product_id": 2,
    "product_name": "Mouse",
    "quantity": 50,
    "low_stock_threshold": 10,
    "status": "In Stock"
  }
]
```

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Product with this barcode already exists"
}
```

### 401 Unauthorized
```json
{
  "detail": "Invalid credentials"
}
```

### 404 Not Found
```json
{
  "detail": "Product not found"
}
```

### 422 Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "price"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

## Payment Methods

Available payment methods:
- `cash`
- `mobile_money`
- `card`

## User Roles

Available user roles:
- `admin` - Full access to all features
- `manager` - Access to reports and inventory management
- `cashier` - Access to sales processing

---

## Rate Limiting

Currently no rate limiting is implemented. Consider adding rate limiting in production.

## Pagination

List endpoints support pagination using `skip` and `limit` query parameters:
```http
GET /products?skip=0&limit=20
```

---

## Best Practices

1. Always validate barcode uniqueness before creating products
2. Check inventory levels before processing sales
3. Use customer_id to track loyalty points
4. Generate receipts immediately after successful sales
5. Run daily reports for business insights
6. Monitor low stock items regularly
7. Backup database regularly

---

## Database Schema

### Users Table
- id (Primary Key)
- username (Unique)
- email (Unique)
- hashed_password
- role (Enum: admin, manager, cashier)
- created_at

### Products Table
- id (Primary Key)
- name
- category
- price
- quantity
- barcode (Unique)
- description
- supplier
- created_at

### Customers Table
- id (Primary Key)
- name
- phone (Unique)
- email
- address
- loyalty_points
- created_at

### Sales Table
- id (Primary Key)
- date
- user_id (Foreign Key)
- customer_id (Foreign Key)
- total_amount
- discount
- tax
- payment_method

### Sales_Items Table
- id (Primary Key)
- sale_id (Foreign Key)
- product_id (Foreign Key)
- quantity
- price

### Inventory Table
- id (Primary Key)
- product_id (Foreign Key, Unique)
- quantity
- low_stock_threshold
- last_updated

### Payments Table
- id (Primary Key)
- sale_id (Foreign Key, Unique)
- amount_paid
- change_given
- payment_method
- transaction_id
- created_at
