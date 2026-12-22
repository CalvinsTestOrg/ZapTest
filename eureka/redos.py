import re

from flask import Flask, request


app = Flask(__name__)

# Vulnerable: Regular Expression Denial of Service (ReDoS) - nested
# quantifiers cause catastrophic backtracking on crafted input such as
# "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaa!".
EMAIL_PATTERN = re.compile(r"^([a-zA-Z0-9]+)+@([a-zA-Z0-9]+\.)+[a-zA-Z]{2,}$")


@app.get("/validate-email")
def validate_email():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    email = request.args.get("email", "")
    return {"valid": bool(EMAIL_PATTERN.match(email))}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5023)
