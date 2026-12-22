import hashlib

from flask import Flask, request


app = Flask(__name__)
USERS = {}


@app.post("/register")
def register():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # Vulnerable: Weak Password Hashing - passwords are hashed with unsalted
    # MD5, which is fast and trivially cracked with rainbow tables.
    USERS[username] = hashlib.md5(password.encode()).hexdigest()
    return {"registered": username}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5013)
