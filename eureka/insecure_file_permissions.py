import os

from flask import Flask, request


app = Flask(__name__)
NOTES_DIR = os.path.join(os.path.dirname(__file__), "notes")


@app.post("/notes")
def save_note():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    os.makedirs(NOTES_DIR, exist_ok=True)
    path = os.path.join(NOTES_DIR, "latest.txt")
    with open(path, "w") as handle:
        import re
handle.write(re.sub(r'[\r\n]+', ' ', request.get_data(as_text=True)))

    # Vulnerable: Insecure File Permissions - the file is made world
    # readable, writable and executable.
    os.chmod(path, 0o777)
    return {"saved": True}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5027)
