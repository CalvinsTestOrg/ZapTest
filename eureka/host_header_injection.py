import secrets

from flask import Flask, request


app = Flask(__name__)

RESET_TOKENS = {}


def send_email(to, body):
    print(f"[email to {to}]\n{body}")


@app.post("/password-reset")
def password_reset():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    email = request.form.get("email", "")
    token = secrets.token_urlsafe(32)
    RESET_TOKENS[token] = email

    # Vulnerable: Host Header Injection / Password Reset Poisoning - the reset
    # link is built from the attacker-controlled Host (or X-Forwarded-Host)
    # header, so the victim's email contains a link to the attacker's domain
    # and clicking it leaks the reset token.
    host = request.headers.get("X-Forwarded-Host") or request.host
    reset_link = f"http://{host}/password-reset/confirm?token={token}"
    send_email(email, f"Reset your password: {reset_link}")

    return f'If that account exists, a reset link was sent. <a href="{reset_link}">Continue</a>'


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5022)
