import os
import zipfile

from flask import Flask, request


app = Flask(__name__)
EXTRACT_DIR = os.path.join(os.path.dirname(__file__), "extracted")


@app.post("/import")
def import_archive():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    archive = zipfile.ZipFile(request.files["archive"])
    written = []

    # Vulnerable: Zip Slip - archive entry names are joined to the target
    # directory without validation, so entries like "../../evil.py" are
    # written outside the extraction directory.
    for entry in archive.infolist():
        destination = os.path.join(EXTRACT_DIR, entry.filename)
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "wb") as out:
            out.write(archive.read(entry))
        written.append(destination)
    return {"extracted": written}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5024)
