import os

from flask import Flask, request


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-secret")


class Notification:
    def __init__(self, user):
        self.user = user
        self.app = app


@app.get("/notify")
def notify():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    template = request.args.get("template", "Hello {n.user}, you have a new message.")
    user = request.args.get("user", "guest")

    # Vulnerable: Python Format String Injection (CWE-134) - the format string
    # itself comes from the user, so attribute/index lookups walk the object
    # graph and leak secrets, e.g. ?template={n.app.config[SECRET_KEY]} or
    # ?template={n.__init__.__globals__[os].environ}.
    return template.format(n=Notification(user))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5032)
