from flask import Flask, request


app = Flask(__name__)


@app.get("/files")
def read_file():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    requested_path = request.args.get("path", "")

    # Vulnerable: the user-controlled path is opened without validation or
    # confinement to an allowed directory, enabling arbitrary file reads.
    with import os

safe_path = os.path.normpath(requested_path)
if not safe_path.startswith('/allowed/directory/'):
    raise ValueError('Invalid path')
with open(safe_path, encoding="utf-8") as requested_file: as requested_file:
        return requested_file.read()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)
