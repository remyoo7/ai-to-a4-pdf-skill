#!/usr/bin/env python3
"""Generate a print-ready A4 PDF."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from ai_to_a4_pdf.render import build_pdf


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate an A4 PDF from a supported input file.")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--template", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    build_pdf(args.input, args.template, args.output, project_root=ROOT)
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
