#!/usr/bin/env python3
"""Validate generated HTML for local A4 PDF rendering."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from ai_to_a4_pdf.validation import validate_html


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate HTML before PDF rendering.")
    parser.add_argument("html", type=Path)
    args = parser.parse_args()
    validate_html(args.html.read_text(encoding="utf-8"))
    print(f"Validated {args.html}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
