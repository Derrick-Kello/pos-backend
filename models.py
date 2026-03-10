from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    MANAGER = "manager"
    CASHIER = "cashier"

class PaymentMethod(str, Enum):
    CASH = "cash"
    MOBILE_MONEY = "mobile_money"
    CARD = "card"

# User Schemas
class UserBase(BaseModel):
    username: str
    email: EmailStr
    role: UserRole = UserRole.CASHIER

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class User(UserBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Product Schemas
class ProductBase(BaseModel):
    name: str
    category: str
    price: float
    quantity: int
    barcode: str
    description: Optional[str] = None
    supplier: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    description: Optional[str] = None
    supplier: Optional[str] = None

class Product(ProductBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Customer Schemas
class CustomerBase(BaseModel):
    name: str
    phone: str
    email: Optional[str] = None
    address: Optional[str] = None

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: int
    loyalty_points: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Sales Item Schema
class SalesItemCreate(BaseModel):
    product_id: int
    quantity: int

class SalesItem(BaseModel):
    id: int
    product_id: int
    quantity: int
    price: float
    
    class Config:
        from_attributes = True

# Sale Schemas
class SaleCreate(BaseModel):
    customer_id: Optional[int] = None
    items: List[SalesItemCreate]
    discount: float = 0.0
    tax: float = 0.0
    payment_method: PaymentMethod
    amount_paid: float

class Sale(BaseModel):
    id: int
    date: datetime
    user_id: int
    customer_id: Optional[int]
    total_amount: float
    discount: float
    tax: float
    payment_method: PaymentMethod
    sales_items: List[SalesItem]
    
    class Config:
        from_attributes = True

# Payment Schema
class Payment(BaseModel):
    id: int
    sale_id: int
    amount_paid: float
    change_given: float
    payment_method: PaymentMethod
    transaction_id: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

# Inventory Schema
class InventoryUpdate(BaseModel):
    quantity: int
    low_stock_threshold: Optional[int] = None

class Inventory(BaseModel):
    id: int
    product_id: int
    quantity: int
    low_stock_threshold: int
    last_updated: datetime
    
    class Config:
        from_attributes = True

# Report Schemas
class SalesReport(BaseModel):
    total_sales: float
    total_transactions: int
    date_range: str

class ProductReport(BaseModel):
    product_id: int
    product_name: str
    quantity_sold: int
    total_revenue: float



    




