from flask import Flask, jsonify, request


app = Flask(__name__)

USERS = {
    1: {"id": 1, "username": "alice", "email": "alice@example.com", "role": "user", "is_admin": False},
}


@app.route("/users/<int:user_id>", methods=["PATCH"])
def update_user(user_id):
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    user = USERS.get(user_id)
    if user is None:
        return jsonify({"error": "not found"}), 404

    # Vulnerable: Mass Assignment - every field in the request body is copied
    # onto the user record with no allowlist, so a caller can send
    # {"role": "admin", "is_admin": true} and escalate their own privileges.
    user.update(request.get_json(force=True) or {})
    return jsonify(user)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5013)
