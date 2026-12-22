import requests
from flask import Flask


app = Flask(__name__)


@app.get("/rates")
def rates():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    # Vulnerable: Improper Certificate Validation - TLS verification is
    # disabled, allowing man-in-the-middle interception of the request.
    response = requests.get("https://api.example.com/rates", verify=False, timeout=5)
    return response.text


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5017)
