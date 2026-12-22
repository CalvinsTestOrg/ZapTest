from flask import Flask, request
from lxml import etree


app = Flask(__name__)

REPORT_XML = b"""<report>
  <item><name>Widget</name><price>9.99</price></item>
  <item><name>Gadget</name><price>24.50</price></item>
</report>"""


@app.post("/report/render")
def render_report():
    """Intentionally vulnerable endpoint used to exercise security scanners."""
    stylesheet = request.form.get("xslt", "")

    # Vulnerable: XSLT Injection (CWE-91) - an attacker-supplied stylesheet is
    # compiled and executed with file and network access enabled, so
    # document('/etc/passwd'), <xsl:value-of select="system-property(...)"/>,
    # or exsl:document can read server files, make outbound requests (SSRF),
    # and write arbitrary files.
    parser = etree.XMLParser(resolve_entities=True, no_network=False)
    xslt_root = etree.XML(stylesheet.encode(), parser)
    access = etree.XSLTAccessControl(
        read_file=True, write_file=True, create_dir=True, read_network=True, write_network=True
    )
    transform = etree.XSLT(xslt_root, access_control=access)
    result = transform(etree.XML(REPORT_XML, parser))
    return str(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5030)
