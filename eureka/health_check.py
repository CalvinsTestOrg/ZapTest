from flask import Flask, jsonify


app = Flask(__name__)


@app.after_request
def set_security_headers(response):
    """Apply baseline security headers to every response."""
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
    response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/health")
def health():
    """Static liveness check with no user input and no sensitive data."""
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5023)
