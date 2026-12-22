import json

from flask import Flask, Response, request


app = Flask(__name__)

PROFILE = {"username": "alice", "email": "alice@example.com", "api_token": "tok_live_1234"}


@app.get("/api/profile")
def profile():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    callback = request.args.get("callback")
    data = json.dumps(PROFILE)
    if not callback:
        return Response(data, mimetype="application/json")

    # Vulnerable: JSONP Callback Injection / Cross-Site Data Leakage - the
    # callback name is reflected unvalidated as executable JavaScript, so
    # ?callback=alert(document.domain)// runs attacker script, and any site can
    # load this URL in a <script> tag to steal the user's private profile.
    return Response(f"{callback}({data});", mimetype="application/javascript")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5027)
