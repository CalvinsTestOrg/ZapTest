from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from flask import Flask


app = Flask(__name__)


@app.post("/keys")
def generate_key():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    # Vulnerable: Weak Cryptographic Key - a 1024-bit RSA key is below the
    # recommended minimum of 2048 bits and is considered breakable.
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    public_pem = private_key.public_key().public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    return {"public_key": public_pem.decode()}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5028)
