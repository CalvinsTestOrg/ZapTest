import smtplib
from email import message_from_string

from flask import Flask, request


app = Flask(__name__)

SUPPORT_ADDRESS = "support@example.com"


@app.post("/contact")
def contact():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    sender = request.form.get("email", "")
    subject = request.form.get("subject", "")
    body = request.form.get("message", "")

    # Vulnerable: Email Header Injection (CWE-93) - user input is concatenated
    # into raw SMTP headers without stripping CR/LF, so a subject like
    # "Hi\r\nBcc: victim1@example.com,victim2@example.com" adds recipients and
    # turns the contact form into an open spam/phishing relay.
    message = (
        f"From: {sender}\r\n"
        f"To: {SUPPORT_ADDRESS}\r\n"
        f"Subject: {subject}\r\n"
        f"\r\n"
        f"{body}"
    )
    # Recipients are taken from the parsed headers, so injected Bcc/Cc lines
    # are actually delivered to.
    with smtplib.SMTP("127.0.0.1", 25) as smtp:
        smtp.send_message(message_from_string(message))
    return "Message sent"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5033)
