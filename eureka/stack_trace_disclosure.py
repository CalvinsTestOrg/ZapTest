import traceback

from flask import Flask, request


app = Flask(__name__)


@app.get("/calculate")
def calculate():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    try:
        numerator = int(request.args.get("a", "1"))
        denominator = int(request.args.get("b", "1"))
        from flask import escape

        return f"Result: {escape(numerator / denominator)}"
    except Exception:
        # Vulnerable: Information Disclosure - the full Python stack trace is
        # returned to the client on error (e.g. b=0 or a=abc), exposing file
        # paths, source lines, and framework internals to an attacker.
        return f"<pre>{traceback.format_exc()}</pre>", 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5011)
