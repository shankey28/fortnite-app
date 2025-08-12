import os
import datetime
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from google.cloud import firestore
import logging


# --- Configuration ---
# Configure basic logging
# In Cloud Run, these logs are automatically sent to Cloud Logging
logging.basicConfig(level=logging.INFO)


# --- Configuration ---
# Initialize Flask app
app = Flask(__name__)

# Initialize Firestore DB
# The library will automatically use the project's credentials on Cloud Run
db = firestore.Client()

# Configure Gemini API
# IMPORTANT: Set the GEMINI_API_KEY environment variable in your deployment environment.
try:
    gemini_api_key = os.environ.get("GEMINI_API_KEY")
    if not gemini_api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set.")
    genai.configure(api_key=gemini_api_key)

    # Log available models for debugging purposes
    available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
    logging.info(f"Available models for generateContent: {available_models}")

    model_name = 'gemini-1.5-pro-latest' # Using the stable versioned model
    logging.info(f"Attempting to use model: {model_name}")
    model = genai.GenerativeModel(model_name)
except Exception as e:
    logging.critical(f"FATAL: Could not configure Gemini API: {e}", exc_info=True)
    model = None

# --- Routes ---
@app.route('/')
def index():
    """Serves the main chat page."""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handles chat messages."""
    if not model:
        return jsonify({"error": "AI model not configured. Check server logs."}), 500

    user_message = request.json.get('message')
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    try:
        # --- Save user message to Firestore ---
        chat_history_collection = db.collection('chat_history')
        chat_history_collection.add({
            'role': 'user',
            'message': user_message,
            'timestamp': datetime.datetime.now(tz=datetime.timezone.utc)
        })
        # Log available models for debugging purposes
        available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        logging.info(f"Available models for generateContent: {available_models}")
        # --- Generate AI response ---
        prompt = f"You are a helpful and knowledgeable Fortnite expert. Your name is 'Fortnite Bot'. Answer the following question concisely. Question: {user_message}"
        response = model.generate_content(prompt)
        ai_message = response.text

        # --- Save AI response to Firestore ---
        chat_history_collection.add({
            'role': 'assistant',
            'message': ai_message,
            'timestamp': datetime.datetime.now(tz=datetime.timezone.utc)
        })

        return jsonify({"reply": ai_message})

    except Exception as e:
        logging.error(f"An error occurred in the chat endpoint: {e}", exc_info=True)

        return jsonify({"error": "An error occurred while processing your request."}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
