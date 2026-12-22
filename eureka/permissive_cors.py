from flask import Flask, request


app = Flask(__name__)


@app.after_request
def add_cors_headers(response):
    # Vulnerable: Overly Permissive CORS - any requesting origin is reflected
    # back and credentials are allowed, so any site can read authenticated
    # responses on behalf of the user.
    origin = request.headers.get("Origin", "*")
    response.headers["Access-Control-Allow-Origin"] = origin
    response.headers["Access-Control-Allow-Credentials"] = "true"
    return response


@app.get("/account")
def account():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    return {"user": "admin", "api_key": "example-api-key"}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5016)
