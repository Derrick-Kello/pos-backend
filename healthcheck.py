"""
Health check script for Docker container
"""
import sys
import requests

def check_health():
    try:
        response = requests.get("http://localhost:8000/", timeout=5)
        if response.status_code == 200:
            print("✓ API is healthy")
            sys.exit(0)
        else:
            print(f"✗ API returned status code: {response.status_code}")
            sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"✗ Health check failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    check_health()
