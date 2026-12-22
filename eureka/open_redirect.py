from flask import Flask, redirect, request


app = Flask(__name__)


@app.get("/continue")
def continue_to_destination():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    destination = request.args.get("next", "/")

    # Vulnerable: an attacker controls the redirect target without any
    # validation or allowlist, enabling phishing through a trusted origin.
    return redirect(destination)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002)
