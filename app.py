from flask import Flask, render_template, request, jsonify
from groq import Groq

# Initialize Flask app
app = Flask(__name__)

# Initialize Groq client (will use your GROQ_API_KEY from environment)
client = Groq()

def get_groq_response(user_message: str) -> str:
    """
    Sends a message to Groq LLM and returns the assistant's reply.
    """
    chat_completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # You can change to another model
        messages=[
            {"role": "system", "content": "You are a compassionate mental health support assistant. "
                                          "Provide supportive, kind, and helpful responses."},
            {"role": "user", "content": user_message},
        ]
    )
    return chat_completion.choices[0].message.content


@app.route("/")
def home():
    """Render the chatbot homepage"""
    return render_template("index.html")  # Make sure you have an index.html for the UI


@app.route("/chat", methods=["POST"])
def chat():
    """
    Endpoint to handle chat requests.
    The frontend sends JSON: { "message": "..." }
    Returns: { "reply": "..." }
    """
    user_message = request.json.get("message", "")

    if not user_message.strip():
        return jsonify({"reply": "Please enter a message to start chatting."})

    # Get LLM response from Groq
    bot_reply = get_groq_response(user_message)

    return jsonify({"reply": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)
