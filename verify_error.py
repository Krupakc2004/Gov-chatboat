
import requests
import json

url = 'http://127.0.0.1:5000/chat'
data = {'message': 'Hello, list some agriculture schemes.'}
headers = {'Content-Type': 'application/json'}

try:
    response = requests.post(url, json=data, headers=headers)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
