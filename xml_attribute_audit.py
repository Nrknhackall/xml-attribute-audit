"""Audit XML well-formedness and duplicate-attribute parser errors."""
from __future__ import annotations
import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def audit(text: str) -> dict[str, object]:
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        line, column = getattr(exc, "position", (None, None))
        message = str(exc)
        kind = "duplicate-attribute" if "duplicate attribute" in message.lower() else "malformed-xml"
        return {"valid": False, "issue": {"kind": kind, "message": message, "line": line, "column": column}}
    elements = list(root.iter())
    return {"valid": True, "rootTag": root.tag, "elementCount": len(elements),
            "attributeCount": sum(len(element.attrib) for element in elements)}

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check XML well-formedness and report duplicate attribute diagnostics.")
    parser.add_argument("input", type=Path)
    args = parser.parse_args(argv)
    try: text = args.input.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 2
    result = {"file": str(args.input), **audit(text)}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["valid"] else 1

if __name__ == "__main__": raise SystemExit(main())
