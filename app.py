import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from functools import wraps

app = Flask(__name__)
CORS(app)

API_KEY = os.environ.get("API_KEY", "mi-api-key-secreta-123")


def require_api_key(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        provided_key = request.headers.get("x-api-key")
        if not provided_key:
            return jsonify({"error": "API key missing"}), 401
        if provided_key != API_KEY:
            return jsonify({"error": "Invalid API key"}), 401
        return f(*args, **kwargs)
    return decorated


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/api/data", methods=["GET"])
@require_api_key
def get_data():
    return jsonify({
        "message": "Protected data",
        "course": "Security Exercise",
        "status": "success"
    }), 200


@app.route("/api/data", methods=["POST"])
@require_api_key
def post_data():
    return jsonify({"message": "POST received"}), 200


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
