"""
Simple test script to verify API endpoints
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_api():
    print("Testing POS System API")
    print("=" * 50)
    
    # Test 1: Root endpoint
    print("\n1. Testing root endpoint...")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    # Test 2: Register user
    print("\n2. Testing user registration...")
    user_data = {
        "username": "testuser",
        "email": "test@pos.com",
        "password": "test123",
        "role": "cashier"
    }
    response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print("✓ User registered successfully")
    
    # Test 3: Login
    print("\n3. Testing login...")
    login_data = {
        "username": "admin",
        "password": "admin123"
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        token = response.json()["access_token"]
        print(f"✓ Login successful. Token: {token[:20]}...")
    
    # Test 4: Get products
    print("\n4. Testing get products...")
    response = requests.get(f"{BASE_URL}/products")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        products = response.json()
        print(f"✓ Found {len(products)} products")
        if products:
            print(f"  First product: {products[0]['name']} - ${products[0]['price']}")
    
    # Test 5: Search products
    print("\n5. Testing product search...")
    response = requests.get(f"{BASE_URL}/products/search/Laptop")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        results = response.json()
        print(f"✓ Found {len(results)} matching products")
    
    # Test 6: Get inventory
    print("\n6. Testing inventory...")
    response = requests.get(f"{BASE_URL}/inventory")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        inventory = response.json()
        print(f"✓ Found {len(inventory)} inventory items")
    
    # Test 7: Get low stock items
    print("\n7. Testing low stock alerts...")
    response = requests.get(f"{BASE_URL}/inventory/low-stock")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        low_stock = response.json()
        print(f"✓ Found {len(low_stock)} low stock items")
    
    # Test 8: Get customers
    print("\n8. Testing customers...")
    response = requests.get(f"{BASE_URL}/customers")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        customers = response.json()
        print(f"✓ Found {len(customers)} customers")
    
    # Test 9: Create a sale
    print("\n9. Testing sale creation...")
    sale_data = {
        "customer_id": 1,
        "items": [
            {"product_id": 2, "quantity": 2},
            {"product_id": 5, "quantity": 3}
        ],
        "discount": 0,
        "tax": 100,
        "payment_method": "cash",
        "amount_paid": 2000
    }
    response = requests.post(f"{BASE_URL}/sales", json=sale_data)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        sale = response.json()
        print(f"✓ Sale created. ID: {sale['id']}, Total: ${sale['total_amount']}")
        sale_id = sale['id']
        
        # Test 10: Get receipt
        print("\n10. Testing receipt generation...")
        response = requests.get(f"{BASE_URL}/sales/{sale_id}/receipt")
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            receipt = response.json()
            print("✓ Receipt generated:")
            print(f"  Transaction ID: {receipt['transaction_id']}")
            print(f"  Total: ${receipt['total']}")
            print(f"  Payment: {receipt['payment_method']}")
    
    # Test 11: Daily sales report
    print("\n11. Testing daily sales report...")
    from datetime import datetime
    today = datetime.now().strftime("%Y-%m-%d")
    response = requests.get(f"{BASE_URL}/reports/daily-sales?date={today}")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        report = response.json()
        print(f"✓ Report generated:")
        print(f"  Total Sales: ${report['total_sales']}")
        print(f"  Transactions: {report['total_transactions']}")
    
    # Test 12: Product performance
    print("\n12. Testing product performance report...")
    response = requests.get(f"{BASE_URL}/reports/product-performance")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        report = response.json()
        print(f"✓ Found performance data for {len(report)} products")
    
    print("\n" + "=" * 50)
    print("API Testing Complete!")
    print("=" * 50)

if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to API. Make sure the server is running:")
        print("  uvicorn main:app --reload")
    except Exception as e:
        print(f"Error: {e}")
