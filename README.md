# XML Attribute Audit

Check whether an XML document is well-formed. The CLI passes the original bytes to the XML parser so the document's declared encoding is honored. Valid documents report the root name and element/attribute counts. Invalid documents report parser diagnostics with line and column; duplicate XML attributes are classified separately when the parser identifies them. Input is read only.

```powershell
python xml_attribute_audit.py document.xml
```

Requires Python 3.10+; uses the standard library. Exit status 0 means valid XML, 1 means an XML diagnostic, and 2 means an input error.

Run tests with `python -m unittest discover -s tests -v`.
