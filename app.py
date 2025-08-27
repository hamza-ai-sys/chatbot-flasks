from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Flask API is running 🚀"})


@app.route("/webhook", methods=["POST"])
def webhook():
    req = request.get_json(force=True)  # Dialogflow request payload
    
    # Extract user query
    user_message = req.get("queryResult", {}).get("queryText", "")
    
    # Simple bot logic
    if "hello" in user_message.lower():
        bot_reply = "Hi there! 👋 How can I help you today?"
    elif "bye" in user_message.lower():
        bot_reply = "Goodbye! Have a great day 😊"
    else:
        bot_reply = "Hmm, I don’t know that yet. But I’m learning!"
    
    # Dialogflow expects 'fulfillmentText'
    return jsonify({"fulfillmentText": bot_reply})


if __name__ == "__main__":
    app.run(port=5000, debug=True)


