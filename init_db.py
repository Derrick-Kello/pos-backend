"""
Initialize database with sample data
"""
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import db_models
from auth import get_password_hash

# Create all tables
db_models.Base.metadata.create_all(bind=engine)

def init_sample_data():
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(db_models.User).first():
            print("Database already initialized!")
            return
        
        # Create sample users
        users = [
            db_models.User(
                username="admin",
                email="admin@pos.com",
                hashed_password=get_password_hash("admin123"),
                role=db_models.UserRole.ADMIN
            ),
            db_models.User(
                username="manager",
                email="manager@pos.com",
                hashed_password=get_password_hash("manager123"),
                role=db_models.UserRole.MANAGER
            ),
            db_models.User(
                username="cashier",
                email="cashier@pos.com",
                hashed_password=get_password_hash("cashier123"),
                role=db_models.UserRole.CASHIER
            )
        ]
        
        for user in users:
            db.add(user)
        
        db.commit()
        print("✓ Users created")
        
        # Create sample products
        products = [
            {
                "name": "Laptop",
                "category": "Electronics",
                "price": 50000.0,
                "quantity": 10,
                "barcode": "LAP001",
                "description": "Dell Laptop 15 inch",
                "supplier": "Dell Inc"
            },
            {
                "name": "Mouse",
                "category": "Electronics",
                "price": 500.0,
                "quantity": 50,
                "barcode": "MOU001",
                "description": "Wireless Mouse",
                "supplier": "Logitech"
            },
            {
                "name": "Keyboard",
                "category": "Electronics",
                "price": 1500.0,
                "quantity": 30,
                "barcode": "KEY001",
                "description": "Mechanical Keyboard",
                "supplier": "Logitech"
            },
            {
                "name": "Monitor",
                "category": "Electronics",
                "price": 15000.0,
                "quantity": 15,
                "barcode": "MON001",
                "description": "24 inch LED Monitor",
                "supplier": "Samsung"
            },
            {
                "name": "USB Cable",
                "category": "Accessories",
                "price": 200.0,
                "quantity": 100,
                "barcode": "USB001",
                "description": "USB Type-C Cable",
                "supplier": "Generic"
            },
            {
                "name": "Headphones",
                "category": "Electronics",
                "price": 2500.0,
                "quantity": 25,
                "barcode": "HEAD001",
                "description": "Wireless Headphones",
                "supplier": "Sony"
            },
            {
                "name": "Webcam",
                "category": "Electronics",
                "price": 3500.0,
                "quantity": 20,
                "barcode": "WEB001",
                "description": "HD Webcam",
                "supplier": "Logitech"
            },
            {
                "name": "Printer",
                "category": "Electronics",
                "price": 8000.0,
                "quantity": 8,
                "barcode": "PRI001",
                "description": "Inkjet Printer",
                "supplier": "HP"
            }
        ]
        
        for product_data in products:
            product = db_models.Product(**product_data)
            db.add(product)
            db.commit()
            db.refresh(product)
            
            # Create inventory entry
            inventory = db_models.Inventory(
                product_id=product.id,
                quantity=product.quantity,
                low_stock_threshold=10
            )
            db.add(inventory)
        
        db.commit()
        print("✓ Products and inventory created")
        
        # Create sample customers
        customers = [
            {
                "name": "John Doe",
                "phone": "+256700000001",
                "email": "john@example.com",
                "address": "Kampala, Uganda",
                "loyalty_points": 100
            },
            {
                "name": "Jane Smith",
                "phone": "+256700000002",
                "email": "jane@example.com",
                "address": "Entebbe, Uganda",
                "loyalty_points": 50
            },
            {
                "name": "Bob Johnson",
                "phone": "+256700000003",
                "email": "bob@example.com",
                "address": "Jinja, Uganda",
                "loyalty_points": 75
            }
        ]
        
        for customer_data in customers:
            customer = db_models.Customer(**customer_data)
            db.add(customer)
        
        db.commit()
        print("✓ Customers created")
        
        print("\n" + "="*50)
        print("Database initialized successfully!")
        print("="*50)
        print("\nSample Login Credentials:")
        print("-" * 50)
        print("Admin:    username: admin    password: admin123")
        print("Manager:  username: manager  password: manager123")
        print("Cashier:  username: cashier  password: cashier123")
        print("-" * 50)
        
    except Exception as e:
        print(f"Error initializing database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_sample_data()
