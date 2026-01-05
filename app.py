# app.py

import json
from flask import Flask, request, jsonify, render_template
from rule_based_chatbot import RuleBasedChatbot

# --- 1. Initialize Flask App ---
app = Flask(__name__)

# --- 2. Initialize Rule-Based Chatbot ---
chatbot = RuleBasedChatbot('intents.json')

# --- 3. Define API Endpoint for Chat ---

@app.route('/')
def index():
    """Render the chat interface."""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """
    API endpoint to get a chatbot response.
    Accepts a JSON object with a "message" key.
    e.g., {"message": "Hello"}
    """
    try:
        # Get message from the POST request
        user_message = request.json['message']

        # Get the response from the chatbot
        response = chatbot.get_response(user_message)

        # Return the response as JSON
        return jsonify({'response': response})

    except Exception as e:
        return jsonify({'error': str(e)}), 400

# --- 4. Run the Flask App ---

if __name__ == '__main__':
    # Running on http://127.0.0.1:5000/
    # You can access this from your local machine.
    app.run(host='0.0.0.0', port=5000, debug=True)
