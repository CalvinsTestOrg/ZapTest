from flask import Flask


app = Flask(__name__)


@app.after_request
def add_server_headers(response):
    """Intentionally vulnerable hook used to exercise security scanners."""
    # Vulnerable: Server / Technology Version Disclosure - exact product and
    # version strings are sent on every response, letting an attacker match
    # the stack against known CVEs without any probing.
    response.headers["Server"] = "Apache/2.4.29 (Ubuntu) OpenSSL/1.0.2g"
    response.headers["X-Powered-By"] = "PHP/5.6.40"
    response.headers["X-AspNet-Version"] = "4.0.30319"
    return response


@app.get("/status")
def status():
    return "OK"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5016)
