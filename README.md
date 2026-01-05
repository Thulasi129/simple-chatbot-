# Simple Chatbot

This is a simple rule-based chatbot built with Python and Flask.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Thulasi129/simple-chatbot.git
    cd simple-chatbot
    ```

2.  **Create a virtual environment and activate it:**
    ```bash
    # On Windows
    python -m venv venv
    venv\Scripts\activate

    # On macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the dependencies:**
    This project requires `Flask`. Make sure your `requirements.txt` is up-to-date, or install it directly:
    ```bash
    pip install Flask
    ```

## Running the application

1.  **Run the Flask server:**
    ```bash
    python app.py
    ```

2.  **Open your browser:**
    Open your web browser and navigate to http://127.0.0.1:5000.

    You should see a chat interface where you can interact with the chatbot.

## How it works

The chatbot uses a set of predefined rules from the `intents.json` file to respond to user messages. The `rule_based_chatbot.py` file contains the logic for the chatbot, and the `app.py` file exposes the chatbot as a web application using Flask.