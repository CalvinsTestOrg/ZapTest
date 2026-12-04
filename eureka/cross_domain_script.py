from flask import Flask


app = Flask(__name__)


@app.get("/dashboard")
def dashboard():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    # Vulnerable: Cross-Domain JavaScript Source File Inclusion without
    # Subresource Integrity - third-party scripts are loaded over plain HTTP
    # with no integrity/crossorigin attributes, so a compromised CDN or a
    # network attacker can swap in malicious JavaScript that runs with this
    # origin's privileges.
    return """
    <html>
      <head>
        <script src="http://code.jquery.com/jquery-1.8.3.min.js"></script>
        <script src="http://cdn.example-analytics.com/tracker.js"></script>
      </head>
      <body><h1>Dashboard</h1></body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5017)
