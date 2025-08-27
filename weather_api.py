import os
import requests

API_KEY = os.getenv("WEATHER_API_KEY")
def get_weather():
    while True:
        city = input("Enter city name (or 'quit' to exit): ")
        if city.lower() == "quit":
            break

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            print(f"Bot: Weather in {city}: {temp}°C, {desc}")
        elif response.status_code == 404:
            print("Bot: City not found, please try again.")
        else:
            print("Bot: Error", response.status_code)
get_weather()