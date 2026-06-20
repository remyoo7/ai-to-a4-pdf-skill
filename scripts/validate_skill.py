#!/usr/bin/env python3
"""Validate the skill manifest and required repository files."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["SKILL.md", "templates/_shared/base.css", "scripts/generate_pdf.py"]


def main() -> int:
    missing = [path for path in REQUIRED if not (ROOT / path).exists()]
    if missing:
        print("Missing required files: " + ", ".join(missing))
        return 1

    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        print("SKILL.md must start with YAML frontmatter")
        return 1
    _, raw_frontmatter, _ = text.split("---", 2)
    data = yaml.safe_load(raw_frontmatter)
    if set(data) != {"name", "description"}:
        print("SKILL.md frontmatter must contain only name and description")
        return 1
    print("Skill OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
