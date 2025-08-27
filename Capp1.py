from flask import Flask, request, jsonify
import requests, os

app = Flask(__name__)

# ----------- Root Route -----------
@app.route("/")
def home():
    return "Hello from Railway!"

# ----------- Helper Functions -----------
def get_weather(city):
    api_key = os.environ.get("WEATHER_API_KEY", "")
    if not city:
        return "Please provide a city name 🌆"
    if not api_key:
        return "Weather API key not set 🔑"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
    response = requests.get(url).json()
    if response.get("cod") != 200:
        return f"Could not find weather for {city} ❌"
    temp = response["main"]["temp"]
    description = response["weather"][0]["description"]
    return f"The weather in {city} is {description} with temperature {temp}°C 🌤️"

def track_order(order_id):
    if not order_id:
        return "Please provide your Order ID"
    sample_status = {
        "1001": "Order 1001 is being packed 📦",
        "1002": "Order 1002 has been shipped 🚚",
        "1003": "Order 1003 has been delivered ✅"
    }
    return sample_status.get(str(order_id), f"No information found for order {order_id} ❌")

# ----------- Webhook Route -----------
@app.route("/webhook", methods=["POST"])
def webhook():
    req = request.get_json(force=True)

    intent = req.get("queryResult", {}).get("intent", {}).get("displayName", "")
    params = req.get("queryResult", {}).get("parameters", {})
    user_message = req.get("queryResult", {}).get("queryText", "")

    if intent == "Greeting":
        reply = "Hi there! 👋 How can I help you today?"
    elif intent == "Farewell":
        reply = "Goodbye! Have a great day 😊"
    elif intent == "Weather Query":
        city = params.get("geo-city", "")
        reply = get_weather(city)
    elif intent == "Order Status":
        order_id = params.get("order-id", "")
        reply = track_order(order_id)
    elif intent == "Working Hours":
        reply = "Our working hours are Mon–Fri, 9AM–6PM 🕘"
    elif intent == "Contact Info":
        reply = "You can contact us at support@example.com ✉️"
    elif intent == "Refund Policy":
        reply = "You can return items within 7 days of delivery 🔄"
    else:
        reply = "I’m still learning 🤖. Can you rephrase that?"

    print(f"User: {user_message}, Intent: {intent}, Reply: {reply}")
    return jsonify({"fulfillmentText": reply})

# ----------- Run Server (for local testing only) -----------
if __name__ == "__main__":
    app.run(debug=True)
