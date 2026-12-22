import secrets

from flask import Flask, jsonify, request


app = Flask(__name__)

PENDING_OTPS = {}


@app.post("/2fa/send")
def send_otp():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    username = request.form.get("username", "")
    PENDING_OTPS[username] = f"{secrets.randbelow(10000):04d}"
    return jsonify({"status": "code sent"})


@app.post("/2fa/verify")
def verify_otp():
    username = request.form.get("username", "")
    code = request.form.get("code", "")

    # Vulnerable: Improper Restriction of Excessive Authentication Attempts
    # (CWE-307) - the 4-digit code never expires, is not invalidated after a
    # wrong guess, and there is no rate limiting or lockout, so an attacker can
    # try all 10,000 codes and bypass two-factor authentication in minutes.
    if PENDING_OTPS.get(username) == code:
        PENDING_OTPS.pop(username, None)
        return jsonify({"status": "authenticated"})
    return jsonify({"status": "invalid code"}), 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5035)
