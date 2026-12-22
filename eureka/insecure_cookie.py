import secrets

from flask import Flask, make_response, request


app = Flask(__name__)


@app.post("/login")
def login():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    username = request.form.get("username", "guest")
    response = make_response(f"Welcome, {username}")

    # Vulnerable: session cookie is set without the HttpOnly, Secure, or
    # SameSite attributes, so it is readable by JavaScript (XSS theft), sent
    # over cleartext HTTP, and attached to cross-site requests (CSRF).
    response.set_cookie(
        "session_id",
        secrets.token_hex(16),
        httponly=False,
        secure=False,
        samesite=None,
    )
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5006)
