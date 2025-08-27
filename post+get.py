import requests

def create_post():
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {
        "title": "Chatbot Learning",
        "body": "I am practicing REST APIs before Flask!",
        "userId": 99
    }

    response = requests.post(url, json=payload)

    if response.status_code == 201:  
        data = response.json()
        print("✅ Post created successfully!")
        print("Response:", data)
        return data["id"]  # return the new post ID
    else:
        print("Error:", response.status_code)
        return None
def get_post(post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("\n📥 Retrieved Post:")
        print("ID:", data["id"])
        print("Title:", data["title"])
        print("Body:", data["body"])
    else:
        print("Error:", response.status_code)
post_id = create_post()
get_post(1)
