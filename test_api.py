import requests

# Your local Flask API endpoint
url = "http://127.0.0.1:5000/"

response = requests.get(url)

if response.status_code == 200:
    print("✅ Success! API Response:")
    print(response.json())
else:
    print("❌ Error:", response.status_code)
