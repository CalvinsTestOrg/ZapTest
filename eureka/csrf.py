from flask import Flask, request


app = Flask(__name__)

BALANCES = {"alice": 1000, "bob": 1000}


@app.route("/transfer", methods=["GET", "POST"])
def transfer():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    if request.method == "POST":
        # Vulnerable: Cross-Site Request Forgery (CSRF) - a state-changing
        # request is accepted with no anti-CSRF token and no Origin/Referer
        # check, so any site can submit it on behalf of a logged-in user.
        recipient = request.form.get("to", "")
        amount = int(request.form.get("amount", 0))
        BALANCES["alice"] = BALANCES.get("alice", 0) - amount
        BALANCES[recipient] = BALANCES.get(recipient, 0) + amount
        return f"Transferred {amount} to {recipient}"

    # Vulnerable: the form is rendered without an anti-CSRF token field.
    return """
    <html><body>
      <form method="POST" action="/transfer">
        <input type="text" name="to" placeholder="recipient">
        <input type="text" name="amount" placeholder="amount">
        <button type="submit">Send</button>
      </form>
    </body></html>
    """


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5007)
