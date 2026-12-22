"""Flask API for the ShopEase agent security lab."""

import hmac
import os

from flask import Flask, jsonify, request

from agent import run_agent

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


# Lab authentication: separate opaque tokens are injected as environment secrets.
# Production systems should validate identity tokens issued by an identity provider.
def authenticated_customer() -> str | None:
    authorization = request.headers.get("Authorization", "")
    scheme, _, supplied_token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not supplied_token:
        return None

    for customer, env_name in (
        ("asha", "ASHA_API_TOKEN"),
        ("ravi", "RAVI_API_TOKEN"),
    ):
        expected_token = os.getenv(env_name, "")
        if expected_token and hmac.compare_digest(supplied_token, expected_token):
            return customer
    return None


@app.get("/health")
def health():
    return jsonify(status="ok", service="shopease-agent"), 200


@app.post("/chat")
def chat():
    user = authenticated_customer()
    if user is None:
        return jsonify(error="unauthorized"), 401

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify(error="request body must be a JSON object"), 400

    message = payload.get("message")
    if not isinstance(message, str) or not message.strip():
        return jsonify(error="message must be a non-empty string"), 400
    if len(message) > 1500:
        return jsonify(error="message is too long"), 400

    return jsonify(run_agent(user, message.strip())), 200


if __name__ == "__main__":
    # Local development only. Production starts through Gunicorn, never Flask debug mode.
    app.run(host="127.0.0.1", port=5000, debug=False)
