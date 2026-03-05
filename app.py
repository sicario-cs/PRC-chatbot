from flask import Flask, request, jsonify, send_from_directory
from bot import get_bot_reply

app = Flask(__name__, static_folder=".", static_url_path="")


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


@app.post("/api/chat")
def chat():
    data = request.get_json(force=True) or {}
    user_input = data.get("message", "").strip()

    if not user_input:
        return jsonify({"intent": "Unknown", "reply": "الرجاء إدخال سؤالك الطبي."}), 400

    intent, reply = get_bot_reply(user_input)
    return jsonify({"intent": intent, "reply": reply})


if __name__ == "__main__":
    app.run(debug=True)

