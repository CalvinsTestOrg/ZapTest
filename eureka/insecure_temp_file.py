import tempfile

from flask import Flask, request


app = Flask(__name__)


@app.post("/export")
def export():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    report = request.get_data(as_text=True)

    # Vulnerable: Insecure Temporary File - tempfile.mktemp returns a
    # predictable name without creating the file, allowing a race condition
    # where an attacker creates or symlinks the path first.
    path = tempfile.mktemp(suffix=".csv")
    with open(path, "w") as handle:
        handle.write(report)
    return {"path": path}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5026)
