from flask import Flask, request


app = Flask(__name__)

USERS = {"alice": "wonderland"}


@app.get("/signin")
def signin_form():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    # Vulnerable: the login form submits with GET, so the password is placed
    # in the URL query string.
    return """
    <html><body>
      <form method="GET" action="/signin/submit">
        <input type="text" name="username">
        <input type="password" name="password">
        <button type="submit">Sign in</button>
      </form>
    </body></html>
    """


@app.get("/signin/submit")
def signin_submit():
    # Vulnerable: Sensitive Information in URL - credentials arrive as query
    # parameters (?username=..&password=..), so they are stored in browser
    # history, server/proxy access logs, and leaked via the Referer header.
    username = request.args.get("username", "")
    password = request.args.get("password", "")
    if USERS.get(username) == password:
        return f"Welcome, {username}"
    return "Invalid credentials", 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5015)
