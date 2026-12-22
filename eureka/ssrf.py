import urllib.request

from flask import Flask, request


app = Flask(__name__)


@app.get("/fetch")
def fetch_url():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    url = request.args.get("url", "")

    # Vulnerable: Server-Side Request Forgery (SSRF) - the server fetches an
    # attacker-controlled URL with no scheme, host, or IP allowlist, exposing
    # internal services, cloud metadata endpoints, and local files (file://).
    with urllib.request.urlopen(url) as response:
        return response.read()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5003)
