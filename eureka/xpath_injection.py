from flask import Flask, request
from lxml import etree


app = Flask(__name__)

USERS_XML = etree.fromstring(
    "<users>"
    "<user><name>admin</name><password>admin-pass</password><role>admin</role></user>"
    "<user><name>guest</name><password>guest-pass</password><role>user</role></user>"
    "</users>"
)


@app.post("/xml-login")
def xml_login():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    name = request.form.get("name", "")
    password = request.form.get("password", "")

    # Vulnerable: XPath Injection - user input is concatenated directly into
    # an XPath expression, allowing authentication bypass.
    query = "//user[name/text()='" + name + "' and password/text()='" + password + "']/role/text()"
    roles = USERS_XML.xpath(query)
    if roles:
        return {"role": str(roles[0])}
    return {"status": "denied"}, 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5019)
