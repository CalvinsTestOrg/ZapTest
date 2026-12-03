from flask import Flask, request


app = Flask(__name__)


@app.get("/calculate")
def calculate():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    expression = request.args.get("expr", "1+1")

    # Vulnerable: Code Injection - user input is passed directly to eval(),
    # allowing execution of arbitrary Python code.
    result = eval(expression)
    return {"result": str(result)}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5010)
