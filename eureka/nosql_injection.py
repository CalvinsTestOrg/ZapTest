from flask import Flask, request
from pymongo import MongoClient


app = Flask(__name__)
users = MongoClient("mongodb://127.0.0.1:27017")["app"]["users"]


@app.post("/api/login")
def api_login():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    body = request.get_json(force=True)

    # Vulnerable: NoSQL Injection - the raw JSON values are used directly in
    # the MongoDB filter, so operators like {"$ne": null} bypass the check.
    user = users.find_one({"username": body.get("username"), "password": body.get("password")})
    if user:
        return {"status": "logged in", "user": user["username"]}
    return {"status": "denied"}, 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5020)
