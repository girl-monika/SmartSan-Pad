from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    msg = data.get('message', '').lower()

    # Demo chatbot logic
    if "diet" in msg:
        reply = "💡 Eat iron-rich foods like spinach, beans, and nuts. Drink plenty of water."
    elif "rest" in msg:
        reply = "😴 Take light rest, avoid stress, and ensure proper sleep."
    elif "health" in msg or "advice" in msg:
        reply = "🌸 Monitor flow, stay hydrated, and consult a doctor if needed."
    else:
        reply = "🤖 I am here to help! Ask about diet, rest, or health advice."

    return jsonify({"reply": reply})

if __name__ == '__main__':
    app.run(debug=True)








