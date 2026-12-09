
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from anthropic import Anthropic

app = Flask(__name__)
CORS(app)

client = Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

@app.route("/", methods=["GET"])
def home():
    return "GPTCore Server is running!"

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        messages = data.get("messages", [])

        response = client.messages.create(
            model="claude-sonnet-5",
            max_tokens=2048,
            messages=messages
        )

        reply = "".join(
            block.text
            for block in response.content
            if block.type == "text"
        )

        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
