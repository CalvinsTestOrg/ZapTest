import subprocess

from flask import Flask, request


app = Flask(__name__)


@app.get("/ping")
def ping():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    host = request.args.get("host", "127.0.0.1")

    # Vulnerable: OS Command Injection - user input is interpolated into a
    # shell command executed with shell=True.
    output = subprocess.check_output(f"ping -c 1 {host}", shell=True)
    return output.decode()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5006)
