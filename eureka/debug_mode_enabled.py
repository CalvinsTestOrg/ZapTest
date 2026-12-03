from flask import Flask, request


app = Flask(__name__)


@app.get("/divide")
def divide():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    a = int(request.args.get("a", "1"))
    b = int(request.args.get("b", "0"))
    return {"result": a / b}


if __name__ == "__main__":
    # Vulnerable: Debug Mode Enabled - the Werkzeug debugger exposes stack
    # traces and an interactive console that allows remote code execution,
    # and the app is bound to all interfaces.
        app.run(host="0.0.0.0", port=5021, debug=False)
