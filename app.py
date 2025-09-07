from flask import Flask, render_template, request, jsonify
import openai
import os
from faqs import faq_data

app = Flask(__name__)
openai.api_key = os.environ.get("OPENAI_API_KEY")

# Maintain conversation history
conversation_history = []

def ask_ai(user_input: str) -> str:
    """Get AI response with context-aware conversation."""
    global conversation_history

    conversation_history.append({"role": "user", "content": user_input})
    conversation_history = conversation_history[-10:]  # Limit to last 10 messages

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "system", "content": "You are a helpful assistant for Iron Lady Academy."}] + conversation_history,
            max_tokens=150
        )
        answer = response.choices[0].message.content.strip()
        conversation_history.append({"role": "assistant", "content": answer})
        return answer
    except:
        return "🤖 Sorry, I couldn't understand that. Please try again."

def get_response(user_input: str) -> str:
    """Return FAQ or AI response based on input."""
    text = user_input.lower()

    if "exit" in text:
        return "🙏 Thank you for exploring Iron Lady Academy! 🚀"
    if "continue" in text:
        return "👍 Great! What would you like to know next? (Programs | Duration | Online/Offline | Certificates | Partnership)"

    # Check FAQ keywords first
    if "program" in text:
        return faq_data["programs"]
    elif "duration" in text:
        return faq_data["duration"]
    elif "online" in text or "offline" in text:
        return faq_data["online/offline"]
    elif "certificate" in text:
        return faq_data["certificates"]
    elif "mentor" in text or "coach" in text:
        return faq_data.get("mentors", "We have experienced mentors available.")
    elif "masterclass" in text or "coach" in text:
        return faq_data["Masterclass"]
    elif "partnership" in text or "collaboration" in text:
        return faq_data["partnership"]
    else:
        # Fallback to AI with context
        return ask_ai(user_input)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_message = request.json.get("message")
    bot_reply = get_response(user_message)
    return jsonify({"reply": bot_reply})

@app.route("/reset", methods=["POST"])
def reset():
    global conversation_history
    conversation_history = []
    return jsonify({"reply": "✅ Conversation history cleared."})

if __name__ == "__main__":
    app.run(debug=True)
