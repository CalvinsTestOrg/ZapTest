import secrets

from flask import Flask, make_response, request


app = Flask(__name__)

SESSIONS = {}
USERS = {"alice": "wonderland", "bob": "builder"}


@app.post("/login")
def login():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    if USERS.get(username) != password:
        return "Invalid credentials", 401

    # Vulnerable: Session Fixation - an attacker-supplied session ID (from the
    # query string or an existing cookie) is kept and bound to the user after
    # login instead of issuing a fresh one, so an attacker who planted the ID
    # can hijack the authenticated session.
    session_id = (
        request.args.get("sid")
        or request.cookies.get("sid")
        or secrets.token_hex(16)
    )
    SESSIONS[session_id] = username

    response = make_response(f"Welcome, {username}")
        response.set_cookie("sid", session_id, httponly=True, secure=True, samesite='Lax')
    return response


@app.get("/me")
def me():
    username = SESSIONS.get(request.cookies.get("sid", ""))
    return f"Logged in as {username}" if username else ("Not logged in", 401)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5012)
