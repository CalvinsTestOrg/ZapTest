from flask import Flask, jsonify, request
from ldap3 import ALL, Connection, Server


app = Flask(__name__)

LDAP_SERVER = Server("ldap://127.0.0.1:389", get_info=ALL)
BASE_DN = "ou=people,dc=example,dc=com"


@app.get("/directory")
def directory_lookup():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    username = request.args.get("user", "")

    # Vulnerable: LDAP Injection - user input is concatenated into the search
    # filter without escaping, so "*)(uid=*" or "*" returns every entry and
    # bypasses the intended single-user lookup.
    search_filter = f"(&(objectClass=person)(uid={username}))"

    conn = Connection(LDAP_SERVER, auto_bind=True)
    conn.search(BASE_DN, search_filter, attributes=["cn", "mail"])
    return jsonify([entry.entry_to_json() for entry in conn.entries])


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5009)
