import requests
import json

# Test the chat endpoint
url = "http://127.0.0.1:5000/chat"
headers = {"Content-Type": "application/json"}
data = {"message": "Hello, I'm feeling anxious today"}

try:
    response = requests.post(url, headers=headers, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error: {e}")
