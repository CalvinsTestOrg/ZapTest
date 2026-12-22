import base64
import os

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from flask import Flask, request


app = Flask(__name__)
KEY = os.urandom(16)


@app.post("/encrypt")
def encrypt():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    data = request.get_data().ljust(16, b"\0")[:16]

    # Vulnerable: Insecure Cipher Mode - AES in ECB mode leaks plaintext
    # patterns because identical blocks encrypt to identical ciphertext.
    encryptor = Cipher(algorithms.AES(KEY), modes.ECB()).encryptor()
    ciphertext = encryptor.update(data) + encryptor.finalize()
    return {"ciphertext": base64.b64encode(ciphertext).decode()}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5025)
