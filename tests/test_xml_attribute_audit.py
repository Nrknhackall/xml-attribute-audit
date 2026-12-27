import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from xml_attribute_audit import audit, main

class XmlAuditTests(unittest.TestCase):
    def test_valid_counts(self):
        self.assertEqual(audit('<root a="1"><child b="2"/></root>'), {"valid": True, "rootTag": "root", "elementCount": 2, "attributeCount": 2})
    def test_duplicate_attribute(self):
        result = audit('<root id="1" id="2"/>')
        self.assertFalse(result["valid"])
        self.assertEqual(result["issue"]["kind"], "duplicate-attribute")
        self.assertIsNotNone(result["issue"]["line"])
    def test_malformed(self):
        result = audit("<root><child></root>")
        self.assertEqual(result["issue"]["kind"], "malformed-xml")
    def test_empty_is_malformed(self):
        self.assertFalse(audit("")["valid"])
    def test_xml_declared_legacy_encoding(self):
        documents = (
            b'<?xml version="1.0" encoding="ISO-8859-1"?><root>caf\xe9</root>',
            '<?xml version="1.0" encoding="UTF-16"?><root>café</root>'.encode("utf-16"),
        )
        for document in documents:
            with self.subTest(document=document[:40]):
                result = audit(document)
                self.assertTrue(result["valid"])
                self.assertEqual(result["rootTag"], "root")
    def test_cli_honors_declared_xml_encoding(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "latin1.xml"
            path.write_bytes(b'<?xml version="1.0" encoding="ISO-8859-1"?><root>caf\xe9</root>')
            output = io.StringIO()
            with redirect_stdout(output):
                self.assertEqual(main([str(path)]), 0)
            self.assertTrue(json.loads(output.getvalue())["valid"])

if __name__ == "__main__": unittest.main()
