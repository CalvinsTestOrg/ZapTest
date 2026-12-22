import urllib.request
from urllib.parse import urlparse

from flask import Flask, abort, request


app = Flask(__name__)


@app.get("/fetch")
def fetch_url():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    url = request.args.get("url", "")
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        abort(400)

    # Vulnerable: Server-Side Request Forgery (SSRF) - the server fetches an
    # attacker-controlled URL with no scheme, host, or IP allowlist, exposing
    # internal services, cloud metadata endpoints, and local files (file://).
    with urllib.request.urlopen(url) as response:
        return response.read()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5003)
