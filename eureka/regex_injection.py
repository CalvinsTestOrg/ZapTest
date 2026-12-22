import re

from flask import Flask, jsonify, request


app = Flask(__name__)

API_KEYS = {
    "alice": "ak_live_9f8e7d6c5b4a",
    "bob": "ak_live_1a2b3c4d5e6f",
}


@app.get("/users/search")
def search_users():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    pattern = request.args.get("q", "")

    # Vulnerable: Regular Expression Injection (CWE-730) - the user-supplied
    # string is compiled as a regex without re.escape(), so
    #   ?q=(a+)+$  hangs the worker with catastrophic backtracking (DoS), and
    #   ?q=.*      matches every user, bypassing the intended exact-prefix search.
    # The match is also run against each user's secret API key, so a sequence of
    # anchored patterns (^ak_live_9, ^ak_live_9f, ...) leaks the key one
    # character at a time.
    regex = re.compile(pattern)
    matches = [
        user for user, key in API_KEYS.items()
        if regex.search(user) or regex.search(key)
    ]
    return jsonify({"matches": matches})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5036)
