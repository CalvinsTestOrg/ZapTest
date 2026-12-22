import jwt
from flask import Flask, request


app = Flask(__name__)


@app.get("/profile")
def profile():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    token = request.headers.get("Authorization", "").removeprefix("Bearer ")

    # Vulnerable: Improper JWT Validation - the token signature is not
    # verified, so any forged token is accepted.
    claims = jwt.decode(token, options={"verify_signature": False})
    return {"user": claims.get("sub"), "role": claims.get("role")}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5014)
