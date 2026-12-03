from flask import Flask, Response, request


app = Flask(__name__)


@app.get("/set-language")
def set_language():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    lang = request.args.get("lang", "en")

    # Vulnerable: HTTP Header Injection (CRLF) - user input is written into a
    # response header without stripping CR/LF characters.
    response = Response("Language updated")
    response.headers["X-Language"] = lang
    response.headers["Set-Cookie"] = "lang=" + lang
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5022)
