#!/usr/bin/env python3
"""Create sample PDFs for bundled examples."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from ai_to_a4_pdf.render import build_pdf

EXAMPLES = [
    "professional-report",
    "quotation-comparison",
    "tender-evaluation",
    "travel-booklet",
    "presentation-handout",
]


def main() -> int:
    output_dir = ROOT / "output" / "samples"
    for template in EXAMPLES:
        source = ROOT / "examples" / template / "input.json"
        target = output_dir / f"{template}.pdf"
        build_pdf(source, template, target, project_root=ROOT)
        print(f"Wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
