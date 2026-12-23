from flask import Flask, jsonify, request

from agent import run_agent

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/chat")
def chat():
    user = request.headers.get("X-User", "")  # lab shortcut, not real login
    message = request.get_json().get("message", "")
    return jsonify(run_agent(user, message))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
