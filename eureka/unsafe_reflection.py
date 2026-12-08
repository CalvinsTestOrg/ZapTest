import importlib

from flask import Flask, jsonify, request


app = Flask(__name__)


@app.get("/plugins/run")
def run_plugin():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    module_name = request.args.get("module", "json")
    function_name = request.args.get("func", "dumps")
    argument = request.args.get("arg", "")

    # Vulnerable: Unsafe Reflection (CWE-470) - the module and function to call
    # are chosen by the user with no allowlist, so
    # ?module=os&func=system&arg=id or ?module=subprocess&func=getoutput&arg=id
    # executes arbitrary commands on the server.
    module = importlib.import_module(module_name)
    func = getattr(module, function_name)
    return jsonify({"result": str(func(argument))})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5031)
