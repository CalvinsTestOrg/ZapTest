import os

from flask import Flask, jsonify, request


app = Flask(__name__)

API_KEY = os.environ.get("ADMIN_API_KEY", "")


def keys_match(provided, expected):
    # Vulnerable: Observable Timing Discrepancy (CWE-208) - the comparison
    # returns as soon as a character differs, so response time leaks how many
    # leading characters are correct and the key can be recovered one
    # character at a time. hmac.compare_digest should be used instead.
    if len(provided) != len(expected):
        return False
    for a, b in zip(provided, expected):
        if a != b:
            return False
    return True


@app.get("/admin/stats")
def admin_stats():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    provided = request.headers.get("X-API-Key", "")
    if not API_KEY or not keys_match(provided, API_KEY):
        return jsonify({"error": "unauthorized"}), 401
    return jsonify({"users": 1024, "revenue": 98765})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5025)
