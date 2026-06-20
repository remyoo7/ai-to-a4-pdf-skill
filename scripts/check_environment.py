#!/usr/bin/env python3
"""Check required Python dependencies."""

from __future__ import annotations

import importlib.util

REQUIRED = ["jinja2", "yaml", "bs4", "weasyprint"]


def main() -> int:
    missing = [name for name in REQUIRED if importlib.util.find_spec(name) is None]
    if missing:
        print("Missing dependencies: " + ", ".join(missing))
        print("Install with: pip install -r requirements.txt")
        return 1
    print("Environment OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
