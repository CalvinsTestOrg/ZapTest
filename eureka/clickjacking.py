from flask import Flask


app = Flask(__name__)


@app.get("/account/delete")
def delete_account_page():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    response = app.make_response(
        """
        <html><body>
          <h1>Delete your account</h1>
          <form method="POST" action="/account/delete">
            <button type="submit">Delete account</button>
          </form>
        </body></html>
        """
    )

    # Vulnerable: Clickjacking - the sensitive page is served without an
    # X-Frame-Options header or a CSP frame-ancestors directive, and the
    # framing protection is explicitly permitted, so any site can embed it in
    # a hidden iframe and trick the user into clicking the button.
    response.headers["X-Frame-Options"] = "ALLOWALL"
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5010)
