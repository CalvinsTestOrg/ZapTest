from flask import Flask, request
from lxml import etree


app = Flask(__name__)


@app.post("/upload-xml")
def upload_xml():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    xml_data = request.get_data()

    # Vulnerable: XML External Entity (XXE) - the parser resolves external
    # entities and loads DTDs from untrusted input.
    parser = etree.XMLParser(resolve_entities=True, load_dtd=True, no_network=False)
    root = etree.fromstring(xml_data, parser)
    return etree.tostring(root).decode()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5008)
