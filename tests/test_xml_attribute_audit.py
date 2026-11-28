import unittest
from xml_attribute_audit import audit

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

if __name__ == "__main__": unittest.main()
