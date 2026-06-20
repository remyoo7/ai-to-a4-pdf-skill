"""Command line interface for AI to A4 PDF."""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path

from ai_to_a4_pdf import __version__
from ai_to_a4_pdf.render import build_pdf


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ai-to-a4-pdf", description="Build print-ready A4 PDFs.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    build = subparsers.add_parser("build", help="Build a PDF from JSON, YAML, Markdown, or text.")
    build.add_argument("input", type=Path, help="Source input file.")
    build.add_argument("--template", required=True, help="Template folder name.")
    build.add_argument("--output", type=Path, required=True, help="PDF output path.")
    build.add_argument("--project-root", type=Path, default=Path.cwd(), help="Repository/project root.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "build":
        build_pdf(args.input, args.template, args.output, project_root=args.project_root)
        return 0
    parser.error(f"Unknown command: {args.command}")
    return 2


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
