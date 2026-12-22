from flask import Flask, Response, request


app = Flask(__name__)


@app.route("/api/echo", methods=["GET", "TRACE", "TRACK"])
def echo():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    if request.method in ("TRACE", "TRACK"):
        # Vulnerable: Insecure HTTP Method / Cross-Site Tracing (XST) - TRACE
        # is enabled and echoes the raw request, including Cookie and
        # Authorization headers, back in the response body, which lets
        # client-side code read credentials that HttpOnly is meant to hide.
        raw = f"{request.method} {request.full_path} {request.environ.get('SERVER_PROTOCOL')}\r\n"
        raw += "".join(f"{k}: {v}\r\n" for k, v in request.headers.items())
        return Response(raw, mimetype="message/http")

    return "OK"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5019)
