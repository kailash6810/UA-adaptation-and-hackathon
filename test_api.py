# -*- coding: utf-8 -*-
"""Quick API test script"""
import requests
import json

# Test health endpoint
print("=" * 60)
print("Testing Health Endpoint")
print("=" * 60)
response = requests.get("http://localhost:8000/api/health")
print(json.dumps(response.json(), indent=2, ensure_ascii=False))

# Test email validation
print("\n" + "=" * 60)
print("Testing Email Validation: राम@नेपाल.नेपाल")
print("=" * 60)
response = requests.post(
    "http://localhost:8000/api/validate/email",
    json={"email": "राम@नेपाल.नेपाल"}
)
print(json.dumps(response.json(), indent=2, ensure_ascii=False))

# Test domain validation
print("\n" + "=" * 60)
print("Testing Domain Validation: नेपाल.नेपाल")
print("=" * 60)
response = requests.post(
    "http://localhost:8000/api/validate/domain",
    json={"domain": "नेपाल.नेपाल"}
)
print(json.dumps(response.json(), indent=2, ensure_ascii=False))

# Test batch validation
print("\n" + "=" * 60)
print("Testing Batch Validation")
print("=" * 60)
response = requests.post(
    "http://localhost:8000/api/validate/batch",
    json={"inputs": ["राम@नेपाल.नेपाल", "user@example.com", "invalid@@"]}
)
result = response.json()
print(f"Total: {result['total']}, Valid: {result['valid_count']}, Invalid: {result['invalid_count']}")
for item in result['results']:
    status = "✅" if item['valid'] else "❌"
    print(f"{status} {item['input']} ({item['type']})")

print("\n" + "=" * 60)
print("✅ All API tests completed successfully!")
print("=" * 60)
