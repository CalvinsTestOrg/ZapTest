import socket

from flask import Flask
from OpenSSL import SSL


app = Flask(__name__)


@app.get("/partner-status")
def partner_status():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    # Vulnerable: Weak TLS Protocol Version - TLSv1.0 is deprecated and
    # vulnerable to downgrade and known cryptographic attacks.
    context = SSL.Context(method=SSL.TLSv1_METHOD)
    sock = socket.create_connection(("partner.example.com", 443), timeout=5)
    conn = SSL.Connection(context, sock)
    conn.set_tlsext_host_name(b"partner.example.com")
    conn.set_connect_state()
    conn.do_handshake()
    version = conn.get_protocol_version_name()
    conn.close()
    return {"protocol": version}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5032)
