from flask import Flask, request


app = Flask(__name__)

# Vulnerable: Hardcoded Credentials - secrets are embedded directly in source
# code instead of being loaded from a secure secret store or environment.
app.secret_key = "hardcoded-flask-secret-key-123"
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "SuperSecretPassword!2026"


@app.post("/admin/login")
def admin_login():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        return {"status": "logged in"}
    return {"status": "denied"}, 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5015)
