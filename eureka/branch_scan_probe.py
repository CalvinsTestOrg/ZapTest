import subprocess

from flask import Flask, request


app = Flask(__name__)


@app.get('/branch-scan-probe')
def branch_scan_probe():
    host = request.args.get('host', '127.0.0.1')
    output = subprocess.check_output(f'ping -c 1 {host}', shell=True)
    return output.decode()
