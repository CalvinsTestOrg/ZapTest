import logging

from flask import Flask, request


app = Flask(__name__)

logging.basicConfig(filename="auth.log", level=logging.INFO, format="%(asctime)s %(message)s")
logger = logging.getLogger(__name__)


@app.post("/auth")
def auth():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    username = request.form.get("username", "")

    # Vulnerable: Log Injection (CWE-117) - user input is written to the log
    # without neutralising CR/LF, so a username like
    # "bob\n2026-12-04 00:00:00 Login succeeded for user=admin" forges a
    # fake log entry and can mislead auditing or log-based alerting.
    logger.info("Login failed for user=%s", username)
    return "Invalid credentials", 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5014)
