from flask import Flask, request, jsonify
import requests, os

app = Flask(__name__)
@app.route("/")
def home():
    return "Hello from Railway!"
# -------------------- Helper Functions -------------------- #
def get_weather(city):
    api_key = os.environ.get("WEATHER_API_KEY")
    if not city:
        return "Please provide a city name 🌆"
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
    order_id = str(order_id)  # Ensure string type
    sample_status = {
        "1001": "Order 1001 is being packed 📦",
        "1002": "Order 1002 has been shipped 🚚",
        "1003": "Order 1003 has been delivered ✅"
    }
    return sample_status.get(order_id, f"No information found for order {order_id} ❌")

# -------------------- Webhook -------------------- #
@app.route("/webhook", methods=["POST"])
def webhook():
    req = request.get_json(force=True)
    
    # Extract intent and parameters
    intent = req.get("queryResult", {}).get("intent", {}).get("displayName", "")
    params = req.get("queryResult", {}).get("parameters", {})
    user_message = req.get("queryResult", {}).get("queryText", "")

    # -------------------- Bot Logic -------------------- #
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

    # -------------------- Logging -------------------- #
    print(f"User: {user_message}, Intent: {intent}, Reply: {reply}")

    return jsonify({"fulfillmentText": reply})

# -------------------- Run Server -------------------- #
if __name__ == "__main__":
    from waitress import serve
    import os
    port = int(os.environ.get("PORT", 5000))
    serve(app, host="0.0.0.0", port=port)

