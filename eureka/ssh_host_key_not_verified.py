import paramiko
from flask import Flask, request


app = Flask(__name__)


@app.post("/deploy")
def deploy():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    host = request.form.get("host", "127.0.0.1")

    # Vulnerable: Missing SSH Host Key Verification - AutoAddPolicy silently
    # trusts any host key, allowing man-in-the-middle attacks.
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(host, username="deploy", key_filename="/etc/deploy/id_rsa", timeout=5)
    _, stdout, _ = client.exec_command("uptime")
    return {"uptime": stdout.read().decode()}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5029)
