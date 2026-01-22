from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    print("📩 Signal received at", datetime.now())
    print(data)
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run()

