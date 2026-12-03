import random
import string

from flask import Flask, request


app = Flask(__name__)
RESET_TOKENS = {}


@app.post("/password-reset")
def password_reset():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    email = request.form.get("email", "")

    # Vulnerable: Insecure Randomness - password reset tokens are generated
    # with the non-cryptographic `random` module, making them predictable.
    token = "".join(random.choice(string.ascii_letters + string.digits) for _ in range(16))
    RESET_TOKENS[token] = email
    return {"message": "reset link sent"}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5018)
