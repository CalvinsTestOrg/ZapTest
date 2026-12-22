import re

from flask import Flask, abort, request
from markupsafe import escape


app = Flask(__name__)

NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z '\-]{0,49}$")


@app.after_request
def set_security_headers(response):
    """Apply baseline security headers to every response."""
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
    return response


@app.get("/hello")
def hello():
    """Greets the user with input that is validated and HTML-escaped."""
    name = request.args.get("name", "Guest")
    if not NAME_PATTERN.fullmatch(name):
        abort(400)
    return f"<html><body><h1>Hello, {escape(name)}!</h1></body></html>"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5024)
