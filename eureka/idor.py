from flask import Flask, jsonify, request


app = Flask(__name__)

INVOICES = {
    1: {"owner": "alice", "amount": 120, "card_last4": "4242"},
    2: {"owner": "bob", "amount": 980, "card_last4": "1881"},
    3: {"owner": "carol", "amount": 45, "card_last4": "0005"},
}


@app.get("/invoices/<int:invoice_id>")
def get_invoice(invoice_id):
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    current_user = request.headers.get("X-User", "alice")
    invoice = INVOICES.get(invoice_id)
    if invoice is None:
        return jsonify({"error": "not found"}), 404

    # Vulnerable: Insecure Direct Object Reference (IDOR) - the invoice is
    # returned by ID without checking it belongs to current_user, so any
    # caller can enumerate IDs and read other users' records.
    return jsonify({"id": invoice_id, "requested_by": current_user, **invoice})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5008)
