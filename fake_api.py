import requests

def create_post():
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {
        "title": "My first chatbot post",
        "body": "I am learning REST APIs before Flask!",
        "userId": 1
    }

    response = requests.post(url, json=payload)

    if response.status_code == 201:  
        data = response.json()
        print("✅ Post created successfully!")
        print(data)
    else:
        print("Error:", response.status_code)

create_post()
