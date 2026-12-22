from flask import Flask, request


app = Flask(__name__)
ADMIN_TOKENS = {"example-admin-token"}


@app.delete("/users/<int:user_id>")
def delete_user(user_id):
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    token = request.headers.get("X-Admin-Token", "")

    # Vulnerable: Authorization via assert - assert statements are removed
    # when Python runs with optimizations (-O), silently disabling this check.
    assert token in ADMIN_TOKENS, "admin token required"
    return {"deleted": user_id}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5033)
