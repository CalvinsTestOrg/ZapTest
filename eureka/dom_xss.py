from flask import Flask


app = Flask(__name__)


@app.get("/search")
def search_page():
    """Intentionally vulnerable page used to exercise security scanners."""
    # Vulnerable: DOM-based Cross-Site Scripting - client-side JavaScript reads
    # the URL fragment / query string and writes it into the page with
    # innerHTML, so /search#<img src=x onerror=alert(1)> executes script
    # entirely in the browser without the payload ever reaching the server.
    return """
    <html>
      <body>
        <h1>Search</h1>
        <div id="results"></div>
        <script>
          var params = new URLSearchParams(window.location.search);
          var term = decodeURIComponent(window.location.hash.slice(1)) || params.get("q") || "";
          document.getElementById("results").innerHTML = "You searched for: " + term;
        </script>
      </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5028)
