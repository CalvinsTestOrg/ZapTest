from flask import Flask, request


app = Flask(__name__)


@app.get("/manual-status-a")
def read_test_file_a():
    requested_path = request.args.get("path", "")
    with open(requested_path, encoding="utf-8") as requested_file:
        return requested_file.read()
