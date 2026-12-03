from flask import Flask, render_template_string, request


app = Flask(__name__)


@app.get("/welcome")
def welcome():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    name = request.args.get("name", "Guest")

    # Vulnerable: Server-Side Template Injection (SSTI) - user input is
    # embedded into the template source before rendering.
    template = "<html><body><h1>Welcome, " + name + "!</h1></body></html>"
    return render_template_string(template)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5009)
