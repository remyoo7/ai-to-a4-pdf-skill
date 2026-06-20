"""Render document data to semantic HTML and A4 PDF."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape

from ai_to_a4_pdf.document import load_document_data, normalize_document
from ai_to_a4_pdf.validation import validate_html


class RenderingError(RuntimeError):
    """Raised when HTML or PDF rendering fails."""


def build_html(
    data: dict[str, Any],
    *,
    template_name: str,
    project_root: str | Path | None = None,
) -> str:
    """Render normalized document data to HTML."""
    root = Path(project_root or Path.cwd())
    templates_dir = root / "templates"
    template_path = templates_dir / template_name / "template.html"
    if not template_path.exists():
        raise RenderingError(f"Template not found: {template_name}")

    env = Environment(
        loader=FileSystemLoader(templates_dir),
        autoescape=select_autoescape(["html", "xml"]),
    )
    template = env.get_template(f"{template_name}/template.html")
    html = template.render(doc=normalize_document(data), template_name=template_name)
    validate_html(html)
    return html


def build_pdf(
    input_path: str | Path,
    template_name: str,
    output_path: str | Path,
    *,
    project_root: str | Path | None = None,
) -> Path:
    """Build a PDF from an input file and template."""
    try:
        from weasyprint import HTML
    except ImportError as exc:  # pragma: no cover - exercised in environments without dependency
        raise RenderingError(
            "WeasyPrint is not installed. Install dependencies with `pip install -r requirements.txt`."
        ) from exc

    root = Path(project_root or Path.cwd())
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    html = build_html(load_document_data(input_path), template_name=template_name, project_root=root)
    HTML(string=html, base_url=str(root)).write_pdf(str(output))
    return output
