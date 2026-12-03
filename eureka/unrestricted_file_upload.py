import os

from flask import Flask, request


app = Flask(__name__)
UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "uploads")


@app.post("/upload")
def upload():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    uploaded = request.files["file"]

    # Vulnerable: Unrestricted File Upload - the client-supplied filename is
    # used as-is, with no extension/content-type validation or sanitization.
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    destination = os.path.join(UPLOAD_DIR, uploaded.filename)
    uploaded.save(destination)
    return {"saved_to": destination}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5012)
