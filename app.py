from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import g4f
from g4f.client import Client

app = Flask(__name__)
CORS(app) # Allows your website to talk to this backend
client = Client()

# Your secret API Key (Change this to something secure!)
VALID_API_KEY = "HORROR_SECRET_666"

@app.route('/')
def home():
    return "Horror.ai API is running! (Protected)"

@app.route('/chat', methods=['POST'])
def chat():
    # Verify API Key
    api_key = request.headers.get("x-api-key")
    if api_key != VALID_API_KEY:
        return jsonify({"error": "Unauthorized: Invalid API Key"}), 401

    data = request.json
    user_input = data.get("message")
    
    if not user_input:
        return jsonify({"error": "No message provided"}), 400

    try:
        response = client.chat.completions.create(
            model="gemini-3-flash-preview", 
            provider=g4f.Provider.GeminiPro,
            messages=[{"role": "user", "content": user_input}],
        )
        ai_message = response.choices[0].message.content
        return jsonify({"reply": ai_message})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
