import base64
import pickle

from flask import Flask, request


app = Flask(__name__)


@app.post("/session")
def load_session():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    data = request.form.get("session", "")

    # Vulnerable: Insecure Deserialization - untrusted, user-supplied data is
    # passed to pickle.loads, which can execute arbitrary code.
    session = pickle.loads(base64.b64decode(data))
    return {"session": str(session)}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5007)
