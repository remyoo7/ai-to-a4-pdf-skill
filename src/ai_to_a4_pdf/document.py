"""Input loading and normalization for A4 document generation."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml


class DocumentInputError(ValueError):
    """Raised when source content cannot be parsed."""


def load_document_data(path: str | Path) -> dict[str, Any]:
    """Load JSON, YAML, Markdown, or plain text input into a document mapping."""
    source = Path(path)
    if not source.exists():
        raise DocumentInputError(f"Input file does not exist: {source}")

    text = source.read_text(encoding="utf-8")
    suffix = source.suffix.lower()

    if suffix == ".json":
        data = json.loads(text)
    elif suffix in {".yaml", ".yml"}:
        data = yaml.safe_load(text) or {}
    elif suffix in {".md", ".markdown"}:
        data = _from_markdown(text)
    elif suffix in {".txt", ""}:
        data = _from_text(text)
    else:
        raise DocumentInputError(f"Unsupported input format: {source.suffix}")

    if isinstance(data, str):
        data = _from_text(data)
    if not isinstance(data, dict):
        raise DocumentInputError("Input must describe a document object or text content.")

    return normalize_document(data)


def normalize_document(data: dict[str, Any]) -> dict[str, Any]:
    """Return a template-friendly document dictionary with safe defaults."""
    title = str(data.get("title") or data.get("name") or "Untitled A4 Document")
    summary = data.get("summary") or data.get("executive_summary") or data.get("description") or ""

    normalized = dict(data)
    normalized["title"] = title
    normalized["summary"] = summary
    normalized.setdefault("subtitle", "")
    normalized.setdefault("date", "")
    normalized.setdefault("prepared_for", "")
    normalized.setdefault("prepared_by", "")
    normalized.setdefault("confidentiality", "Confidential - prepared for review.")
    normalized.setdefault("sections", [])
    normalized.setdefault("findings", [])
    normalized.setdefault("recommendations", [])
    normalized.setdefault("items", [])
    normalized["items_list"] = normalized["items"]
    normalized.setdefault("tables", [])
    normalized.setdefault("appendices", [])
    return normalized


def _from_markdown(text: str) -> dict[str, Any]:
    lines = text.splitlines()
    title = "Markdown Document"
    body: list[str] = []
    for line in lines:
        if line.startswith("# "):
            title = line[2:].strip() or title
        else:
            body.append(line)

    return {"title": title, "summary": "\n".join(body).strip()}


def _from_text(text: str) -> dict[str, Any]:
    stripped = text.strip()
    first_line = next((line.strip() for line in stripped.splitlines() if line.strip()), "Plain Text Document")
    return {"title": first_line[:120], "summary": stripped}
