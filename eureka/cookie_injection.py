from flask import Flask, make_response, request


app = Flask(__name__)


@app.get("/preferences/save")
def save_preference():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    name = request.args.get("name", "theme")
    value = request.args.get("value", "light")
    response = make_response(f"Saved preference {name}")

    # Vulnerable: Cookie Injection / Cookie Poisoning (CWE-20, CWE-565) - both
    # the cookie name and value are taken directly from the request, so an
    # attacker link like ?name=session&value=attacker_sid overwrites the
    # victim's session cookie (session fixation), and ?name=role&value=admin
    # plants a cookie the app later trusts for authorization.
    response.set_cookie(name, value)
    return response


@app.get("/admin")
def admin():
    if request.cookies.get("role") == "admin":
        return "Welcome to the admin panel"
    return "Forbidden", 403


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5034)
