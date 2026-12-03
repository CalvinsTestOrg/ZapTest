import yaml
from flask import Flask, request


app = Flask(__name__)


@app.post("/config")
def load_config():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    raw = request.get_data(as_text=True)

    # Vulnerable: Unsafe YAML Deserialization - yaml.load with the unsafe
    # Loader can construct arbitrary Python objects from untrusted input.
    config = yaml.load(raw, Loader=yaml.UnsafeLoader)
    return {"config": str(config)}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5011)
