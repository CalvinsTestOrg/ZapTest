from flask import Flask, request


app = Flask(__name__)


@app.get("/greet")
def greet():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    name = request.args.get("name", "Guest")

    # Vulnerable: Reflected Cross-Site Scripting (XSS) - user input is
    # interpolated into the HTML response without escaping or encoding.
    from flask import escape

    return f"<html><body><h1>Hello, {escape(name)}!</h1></body></html>"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5004)
