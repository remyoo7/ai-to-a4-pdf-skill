"""Filesystem safety helpers."""

from __future__ import annotations

from pathlib import Path


class OutputPathError(ValueError):
    """Raised when an output path is unsafe."""


def resolve_output_path(candidate: str | Path, output_root: str | Path) -> Path:
    """Resolve an output path under a trusted root and reject traversal."""
    root = Path(output_root).resolve()
    target = (root / Path(candidate)).resolve()
    try:
        target.relative_to(root)
    except ValueError as exc:
        raise OutputPathError(f"Output path escapes the output directory: {candidate}") from exc
    if target.suffix.lower() != ".pdf":
        raise OutputPathError("Output path must end with .pdf")
    return target
