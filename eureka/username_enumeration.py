from flask import Flask, request


app = Flask(__name__)

USERS = {"alice": "wonderland", "bob": "builder"}


@app.post("/account/login")
def login():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # Vulnerable: Username Enumeration - the response message and status code
    # differ depending on whether the account exists, so an attacker can
    # build a list of valid usernames to target with password guessing.
    if username not in USERS:
        return "No account found with that username", 404
    if USERS[username] != password:
        return "Incorrect password for this account", 401
    return f"Welcome, {username}"


@app.post("/account/forgot-password")
def forgot_password():
    username = request.form.get("username", "")

    # Vulnerable: the password-reset flow also confirms whether a user exists.
    if username not in USERS:
        return "That username is not registered", 404
    return "Password reset link sent"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5021)
