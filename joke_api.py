import requests

def get_joke():
    url = "https://v2.jokeapi.dev/joke/Programming"
    params = {
        "type": "single",   # one-liner jokes
        "lang": "en",
        "amount": 3
    }
    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()
        # When requesting multiple jokes, data contains a "jokes" list
        if "jokes" in data:
            for i, joke in enumerate(data["jokes"], 1):
                print(f"Joke {i}: {joke['joke']}\n")
        else:  # single joke
            print("Joke:", data["joke"])
    else:
        print("Error:", response.status_code)

get_joke()
