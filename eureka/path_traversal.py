from flask import Flask, request


app = Flask(__name__)


@app.get("/files")
def read_file():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    import os

# Validate and restrict the requested path to a safe directory
allowed_directory = '/safe/directory/'
requested_path = request.args.get("path", "")

# Ensure the requested path is within the allowed directory
if not os.path.commonpath([allowed_directory, os.path.abspath(requested_path)]) == allowed_directory:
    raise ValueError("Invalid path requested")

with open(os.path.join(allowed_directory, requested_path), encoding="utf-8") as requested_file:
    return requested_file.read()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)
