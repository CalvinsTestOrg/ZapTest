import sqlite3

from flask import Flask, request


app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER, username TEXT, email TEXT)")
    conn.execute("INSERT INTO users VALUES (1, 'admin', 'admin@example.com')")
    conn.execute("INSERT INTO users VALUES (2, 'guest', 'guest@example.com')")
    return conn


@app.get("/user")
def get_user():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    username = request.args.get("username", "")

    # Vulnerable: SQL Injection - user input is concatenated directly into
    # the SQL query instead of using parameterized queries.
    query = "SELECT id, username, email FROM users WHERE username = '" + username + "'"
    rows = get_db().execute(query).fetchall()
    return {"results": rows}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5005)
