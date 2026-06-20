from pathlib import Path

import pytest

from ai_to_a4_pdf.validation import HtmlValidationError, validate_html

ROOT = Path(__file__).resolve().parents[1]


def test_validate_html_accepts_rendered_template():
    html = (ROOT / "templates" / "professional-report" / "template.html").read_text(encoding="utf-8")

    validate_html(html)


def test_validate_html_rejects_missing_print_css():
    with pytest.raises(HtmlValidationError, match="A4"):
        validate_html("<html><body><h1>No page CSS</h1></body></html>")


def test_validate_html_rejects_remote_resources():
    html = """
    <html>
      <head><style>@page { size: A4; margin: 18mm; }</style></head>
      <body><img src="https://example.com/logo.png" alt="remote"></body>
    </html>
    """

    with pytest.raises(HtmlValidationError, match="remote"):
        validate_html(html)
