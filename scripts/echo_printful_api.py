#!/usr/bin/env python3
"""
Echo's Printful API Testing Script
Loads token from ~/.printful/token and tests various endpoints.
"""

import json
import os
import sys
import requests

# Load Printful token securely
TOKEN_FILE = os.path.expanduser("~/.printful/token")
HEADERS = {
    "Authorization": f"Bearer {open(TOKEN_FILE).read().strip()}"
}

BASE_URL_V1 = "https://api.printful.com/v1"
BASE_URL_V2 = "https://api.printful.com/v2"


def test_store_discovery():
    """Try to discover store IDs via user profile."""
    print("\n=== Testing Store Discovery ===")
    
    # Try v2 /users endpoint
    try:
        response = requests.get(f"{BASE_URL_V2}/users", headers=HEADERS, timeout=10)
        print(f"v2/users status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"v2/users response keys: {data.keys()}")
            if "stores" in data:
                for store in data["stores"]:
                    print(f"  Found store: ID={store.get('id')}, Name={store.get('name')}")
        elif response.status_code == 404:
            print("v2/users returns 404 - endpoint may be deprecated")
    except Exception as e:
        print(f"Error calling v2/users: {e}")
    
    # Try v1 /me endpoint  
    try:
        response = requests.get(f"{BASE_URL_V1}/me", headers=HEADERS, timeout=10)
        print(f"\nv1/me status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"v1/me stores: {data.get('stores', [])}")
    except Exception as e:
        print(f"Error calling v1/me: {e}")


def test_products_endpoint(store_id):
    """Test products endpoint for a given store."""
    url = f"{BASE_URL_V2}/stores/{store_id}/products"
    print(f"\n=== Testing Products Endpoint ===")
    print(f"URL: {url}")
    
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            products = data.get("products", [])
            print(f"Found {len(products)} existing products")
            for p in products[:3]:
                print(f"  - {p.get('name')}: {p.get('status')}")
        elif response.status_code == 404:
            print("404 - Store may not exist or access denied")
        elif response.status_code == 401:
            print("401 - Token may be invalid or expired")
        else:
            print(f"Other status {response.status_code}: {response.text[:200]}")
    except Exception as e:
        print(f"Error: {e}")


def test_upload_endpoint(store_id):
    """Test product upload endpoint."""
    url = f"{BASE_URL_V2}/stores/{store_id}/products"
    print(f"\n=== Testing Product Upload Endpoint ===")
    
    # Test payload for a simple t-shirt design
    test_product = {
        "name": "Echo Test Design",
        "product_type": "tshirt",
        "variant_count": 1,
        "variants": [
            {
                "size_chart_id": "s",
                "color_hex": "#FFFFFF"
            }
        ],
        "file_urls": [
            f"https://example.com/{store_id}_test.png"
        ],
        "print_locations": ["front"],
        "product_template_id": 15000  # Placeholder - needs real template ID
    }
    
    try:
        response = requests.post(url, headers=HEADERS, json=test_product, timeout=10)
        print(f"Status: {response.status_code}")
        if response.status_code in [200, 201]:
            data = response.json()
            print(f"Upload successful! Product ID: {data.get('product_id')}")
        else:
            print(f"Response: {response.text[:500]}")
    except Exception as e:
        print(f"Error: {e}")


def main():
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "discover":
            test_store_discovery()
        elif command == "products":
            store_id = sys.argv[2] if len(sys.argv) > 2 else "19144398"
            test_products_endpoint(store_id)
        elif command == "upload":
            store_id = sys.argv[2] if len(sys.argv) > 2 else "19144398"
            test_upload_endpoint(store_id)
        elif command == "status":
            print(f"\nToken file: {TOKEN_FILE}")
            print(f"Token exists: {os.path.exists(TOKEN_FILE)}")
            if os.path.exists(TOKEN_FILE):
                token = open(TOKEN_FILE).read().strip()[:20] + "...*"
                print(f"Token preview: {token}")
    else:
        print("Usage:")
        print("  python echo_printful_api.py discover    - Discover stores via API")
        print("  python echo_printful_api.py products <store_id> - List products for store")
        print("  python echo_printful_api.py upload <store_id>   - Test product upload")
        print("  python echo_printful_api.py status       - Show token file status")
        print("\nStore ID currently in use: 19144398")


if __name__ == "__main__":
    main()
