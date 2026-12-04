import os

from flask import Flask, abort, send_from_directory


app = Flask(__name__)

FILES_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


@app.get("/files/")
@app.get("/files/<path:subpath>")
def browse(subpath=""):
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    target = os.path.abspath(os.path.join(FILES_ROOT, subpath))
    if not target.startswith(FILES_ROOT):
        abort(404)

    if os.path.isfile(target):
        return send_from_directory(os.path.dirname(target), os.path.basename(target))

    # Vulnerable: Directory Browsing / Listing - an auto-generated index of the
    # application's source tree is served to anyone, revealing file names,
    # backups, and config files (e.g. Jenkinsfile, .git) for further attacks.
    entries = "".join(
        f'<li><a href="/files/{os.path.join(subpath, name)}">{name}</a></li>'
        for name in sorted(os.listdir(target))
    )
    return f"<html><head><title>Index of /{subpath}</title></head><body><h1>Index of /{subpath}</h1><ul>{entries}</ul></body></html>"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5018)
