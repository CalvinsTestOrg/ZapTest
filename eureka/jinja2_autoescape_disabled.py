from flask import Flask, request
from jinja2 import Environment


app = Flask(__name__)

# Vulnerable: Jinja2 Autoescape Disabled - templates rendered from this
# environment do not HTML-escape variables, enabling cross-site scripting.
env = Environment(autoescape=False)
PROFILE_TEMPLATE = env.from_string("<html><body><p>Bio: {{ bio }}</p></body></html>")


@app.get("/profile-card")
def profile_card():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    bio = request.args.get("bio", "")
    return PROFILE_TEMPLATE.render(bio=bio)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5031)
