import ftplib
import io

from flask import Flask, request


app = Flask(__name__)


@app.post("/backup")
def backup():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # Vulnerable: Cleartext Transmission of Credentials - plain FTP sends the
    # username, password and file contents unencrypted over the network.
    ftp = ftplib.FTP("backup.example.com")
    ftp.login(username, password)
    ftp.storbinary("STOR backup.txt", io.BytesIO(request.files["file"].read()))
    ftp.quit()
    return {"status": "uploaded"}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5030)
