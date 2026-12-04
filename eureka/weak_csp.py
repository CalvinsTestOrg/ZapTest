from flask import Flask, request


app = Flask(__name__)


@app.after_request
def add_csp(response):
    """Intentionally vulnerable hook used to exercise security scanners."""
    # Vulnerable: Weak Content Security Policy - the policy allows inline
    # scripts, eval(), and scripts/objects/frames from any origin, so it
    # provides no real protection against XSS or content injection.
    response.headers["Content-Security-Policy"] = (
        "default-src *; "
        "script-src * 'unsafe-inline' 'unsafe-eval' data:; "
        "object-src *; "
        "frame-ancestors *"
    )
    return response


@app.get("/profile")
def profile():
    bio = request.args.get("bio", "")
    return f"<html><body><h1>Profile</h1><div>{bio}</div></body></html>"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5020)
