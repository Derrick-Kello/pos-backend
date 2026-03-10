from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

import models
import db_models
from database import engine, get_db
from auth import verify_password, get_password_hash, create_access_token

# Create database tables
db_models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="POS System API", version="1.0.0")

# ==================== AUTHENTICATION ====================

@app.post("/auth/register", response_model=models.User, tags=["Authentication"])
def register_user(user: models.UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    db_user = db.query(db_models.User).filter(db_models.User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    hashed_password = get_password_hash(user.password)
    db_user = db_models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.post("/auth/login", tags=["Authentication"])
def login(user_login: models.UserLogin, db: Session = Depends(get_db)):
    """Login and get access token"""
    user = db.query(db_models.User).filter(db_models.User.username == user_login.username).first()
    if not user or not verify_password(user_login.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    access_token = create_access_token(
        data={"sub": user.username, "role": user.role.value},
        expires_delta=timedelta(minutes=30)
    )
    return {"access_token": access_token, "token_type": "bearer", "role": user.role.value}

@app.get("/users", response_model=List[models.User], tags=["Users"])
def get_users(db: Session = Depends(get_db)):
    """Get all users"""
    return db.query(db_models.User).all()

# ==================== PRODUCT MANAGEMENT ====================

@app.post("/products", response_model=models.Product, tags=["Products"])
def create_product(product: models.ProductCreate, db: Session = Depends(get_db)):
    """Add a new product"""
    db_product = db.query(db_models.Product).filter(db_models.Product.barcode == product.barcode).first()
    if db_product:
        raise HTTPException(status_code=400, detail="Product with this barcode already exists")
    
    db_product = db_models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    
    # Create inventory entry
    inventory = db_models.Inventory(product_id=db_product.id, quantity=product.quantity)
    db.add(inventory)
    db.commit()
    
    return db_product

@app.get("/products", response_model=List[models.Product], tags=["Products"])
def get_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all products"""
    return db.query(db_models.Product).offset(skip).limit(limit).all()

@app.get("/products/{product_id}", response_model=models.Product, tags=["Products"])
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Get product by ID"""
    product = db.query(db_models.Product).filter(db_models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.get("/products/barcode/{barcode}", response_model=models.Product, tags=["Products"])
def get_product_by_barcode(barcode: str, db: Session = Depends(get_db)):
    """Get product by barcode"""
    product = db.query(db_models.Product).filter(db_models.Product.barcode == barcode).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.put("/products/{product_id}", response_model=models.Product, tags=["Products"])
def update_product(product_id: int, product_update: models.ProductUpdate, db: Session = Depends(get_db)):
    """Update product"""
    db_product = db.query(db_models.Product).filter(db_models.Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    for key, value in product_update.dict(exclude_unset=True).items():
        setattr(db_product, key, value)
    
    db.commit()
    db.refresh(db_product)
    return db_product

@app.delete("/products/{product_id}", tags=["Products"])
def delete_product(product_id: int, db: Session = Depends(get_db)):
    """Delete product"""
    db_product = db.query(db_models.Product).filter(db_models.Product.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db.delete(db_product)
    db.commit()
    return {"message": "Product deleted successfully"}

@app.get("/products/search/{query}", response_model=List[models.Product], tags=["Products"])
def search_products(query: str, db: Session = Depends(get_db)):
    """Search products by name or category"""
    products = db.query(db_models.Product).filter(
        (db_models.Product.name.contains(query)) | 
        (db_models.Product.category.contains(query))
    ).all()
    return products

# ==================== CUSTOMER MANAGEMENT ====================

@app.post("/customers", response_model=models.Customer, tags=["Customers"])
def create_customer(customer: models.CustomerCreate, db: Session = Depends(get_db)):
    """Register a new customer"""
    db_customer = db.query(db_models.Customer).filter(db_models.Customer.phone == customer.phone).first()
    if db_customer:
        raise HTTPException(status_code=400, detail="Customer with this phone already exists")
    
    db_customer = db_models.Customer(**customer.dict())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

@app.get("/customers", response_model=List[models.Customer], tags=["Customers"])
def get_customers(db: Session = Depends(get_db)):
    """Get all customers"""
    return db.query(db_models.Customer).all()

@app.get("/customers/{customer_id}", response_model=models.Customer, tags=["Customers"])
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    """Get customer by ID"""
    customer = db.query(db_models.Customer).filter(db_models.Customer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@app.get("/customers/{customer_id}/history", response_model=List[models.Sale], tags=["Customers"])
def get_customer_history(customer_id: int, db: Session = Depends(get_db)):
    """Get customer purchase history"""
    return db.query(db_models.Sale).filter(db_models.Sale.customer_id == customer_id).all()


# ==================== INVENTORY MANAGEMENT ====================

@app.get("/inventory", response_model=List[models.Inventory], tags=["Inventory"])
def get_inventory(db: Session = Depends(get_db)):
    """Get all inventory"""
    return db.query(db_models.Inventory).all()

@app.get("/inventory/low-stock", tags=["Inventory"])
def get_low_stock_items(db: Session = Depends(get_db)):
    """Get products with low stock"""
    low_stock = db.query(db_models.Inventory).filter(
        db_models.Inventory.quantity <= db_models.Inventory.low_stock_threshold
    ).all()
    return low_stock

@app.put("/inventory/{product_id}", response_model=models.Inventory, tags=["Inventory"])
def update_inventory(product_id: int, inventory_update: models.InventoryUpdate, db: Session = Depends(get_db)):
    """Update inventory for a product"""
    inventory = db.query(db_models.Inventory).filter(db_models.Inventory.product_id == product_id).first()
    if not inventory:
        raise HTTPException(status_code=404, detail="Inventory not found")
    
    inventory.quantity = inventory_update.quantity
    if inventory_update.low_stock_threshold:
        inventory.low_stock_threshold = inventory_update.low_stock_threshold
    inventory.last_updated = datetime.utcnow()
    
    db.commit()
    db.refresh(inventory)
    return inventory

# ==================== SALES PROCESSING ====================

@app.post("/sales", response_model=models.Sale, tags=["Sales"])
def create_sale(sale: models.SaleCreate, db: Session = Depends(get_db)):
    """Process a new sale"""
    # Calculate total
    total = 0
    sales_items = []
    
    for item in sale.items:
        product = db.query(db_models.Product).filter(db_models.Product.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        
        # Check inventory
        inventory = db.query(db_models.Inventory).filter(db_models.Inventory.product_id == item.product_id).first()
        if not inventory or inventory.quantity < item.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for {product.name}")
        
        item_total = product.price * item.quantity
        total += item_total
        
        sales_items.append({
            "product_id": item.product_id,
            "quantity": item.quantity,
            "price": product.price
        })
        
        # Update inventory
        inventory.quantity -= item.quantity
    
    # Apply discount and tax
    total = total - sale.discount + sale.tax
    
    # Create sale
    db_sale = db_models.Sale(
        user_id=1,  # Default user, should come from auth token
        customer_id=sale.customer_id,
        total_amount=total,
        discount=sale.discount,
        tax=sale.tax,
        payment_method=sale.payment_method
    )
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    
    # Create sales items
    for item in sales_items:
        db_item = db_models.SalesItem(sale_id=db_sale.id, **item)
        db.add(db_item)
    
    # Create payment
    change = sale.amount_paid - total
    if change < 0:
        raise HTTPException(status_code=400, detail="Insufficient payment")
    
    payment = db_models.Payment(
        sale_id=db_sale.id,
        amount_paid=sale.amount_paid,
        change_given=change,
        payment_method=sale.payment_method
    )
    db.add(payment)
    
    # Update customer loyalty points
    if sale.customer_id:
        customer = db.query(db_models.Customer).filter(db_models.Customer.id == sale.customer_id).first()
        if customer:
            customer.loyalty_points += int(total / 100)  # 1 point per 100 currency units
    
    db.commit()
    db.refresh(db_sale)
    return db_sale

@app.get("/sales", response_model=List[models.Sale], tags=["Sales"])
def get_sales(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all sales"""
    return db.query(db_models.Sale).offset(skip).limit(limit).all()

@app.get("/sales/{sale_id}", response_model=models.Sale, tags=["Sales"])
def get_sale(sale_id: int, db: Session = Depends(get_db)):
    """Get sale by ID"""
    sale = db.query(db_models.Sale).filter(db_models.Sale.id == sale_id).first()
    if not sale:
        raise HTTPException(status_code=404, detail="Sale not found")
    return sale

@app.get("/sales/{sale_id}/receipt", tags=["Sales"])
def get_receipt(sale_id: int, db: Session = Depends(get_db)):
    """Generate receipt for a sale"""
    sale = db.query(db_models.Sale).filter(db_models.Sale.id == sale_id).first()
    if not sale:
        raise HTTPException(status_code=404, detail="Sale not found")
    
    items = []
    for item in sale.sales_items:
        items.append({
            "product_name": item.product.name,
            "quantity": item.quantity,
            "price": item.price,
            "total": item.quantity * item.price
        })
    
    receipt = {
        "store_name": "POS System",
        "transaction_id": sale.id,
        "date": sale.date.strftime("%Y-%m-%d %H:%M:%S"),
        "cashier": sale.user.username,
        "items": items,
        "subtotal": sum(item["total"] for item in items),
        "discount": sale.discount,
        "tax": sale.tax,
        "total": sale.total_amount,
        "payment_method": sale.payment_method.value,
        "amount_paid": sale.payment.amount_paid,
        "change": sale.payment.change_given
    }
    return receipt

# ==================== REPORTING & ANALYTICS ====================

@app.get("/reports/daily-sales", tags=["Reports"])
def daily_sales_report(date: str, db: Session = Depends(get_db)):
    """Get daily sales report (date format: YYYY-MM-DD)"""
    try:
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD")
    
    sales = db.query(db_models.Sale).filter(
        db_models.Sale.date >= datetime.combine(target_date, datetime.min.time()),
        db_models.Sale.date < datetime.combine(target_date, datetime.max.time())
    ).all()
    
    total_sales = sum(sale.total_amount for sale in sales)
    total_transactions = len(sales)
    
    return {
        "date": date,
        "total_sales": total_sales,
        "total_transactions": total_transactions,
        "sales": sales
    }

@app.get("/reports/product-performance", tags=["Reports"])
def product_performance_report(db: Session = Depends(get_db)):
    """Get product performance report"""
    from sqlalchemy import func
    
    results = db.query(
        db_models.Product.id,
        db_models.Product.name,
        func.sum(db_models.SalesItem.quantity).label("quantity_sold"),
        func.sum(db_models.SalesItem.quantity * db_models.SalesItem.price).label("total_revenue")
    ).join(db_models.SalesItem).group_by(db_models.Product.id).all()
    
    report = []
    for result in results:
        report.append({
            "product_id": result.id,
            "product_name": result.name,
            "quantity_sold": result.quantity_sold or 0,
            "total_revenue": result.total_revenue or 0
        })
    
    return report

@app.get("/reports/cashier-performance", tags=["Reports"])
def cashier_performance_report(db: Session = Depends(get_db)):
    """Get cashier performance report"""
    from sqlalchemy import func
    
    results = db.query(
        db_models.User.id,
        db_models.User.username,
        func.count(db_models.Sale.id).label("total_transactions"),
        func.sum(db_models.Sale.total_amount).label("total_sales")
    ).join(db_models.Sale).group_by(db_models.User.id).all()
    
    report = []
    for result in results:
        report.append({
            "user_id": result.id,
            "username": result.username,
            "total_transactions": result.total_transactions or 0,
            "total_sales": result.total_sales or 0
        })
    
    return report

@app.get("/reports/inventory-status", tags=["Reports"])
def inventory_status_report(db: Session = Depends(get_db)):
    """Get inventory status report"""
    inventory_items = db.query(db_models.Inventory).join(db_models.Product).all()
    
    report = []
    for item in inventory_items:
        status = "Low Stock" if item.quantity <= item.low_stock_threshold else "In Stock"
        report.append({
            "product_id": item.product_id,
            "product_name": item.product.name,
            "quantity": item.quantity,
            "low_stock_threshold": item.low_stock_threshold,
            "status": status
        })
    
    return report

# ==================== ROOT ENDPOINT ====================

@app.get("/", tags=["Root"])
def root():
    """Welcome endpoint"""
    return {
        "message": "Welcome to POS System API",
        "version": "1.0.0",
        "docs": "/docs"
    }
