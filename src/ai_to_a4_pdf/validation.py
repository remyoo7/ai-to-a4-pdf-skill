"""HTML validation checks for local, print-safe PDF generation."""

from __future__ import annotations

from bs4 import BeautifulSoup


class HtmlValidationError(ValueError):
    """Raised when generated HTML is unsafe or not print-ready."""


def validate_html(html: str) -> None:
    """Validate generated HTML before it is passed to WeasyPrint."""
    includes_shared_css = '{% include "_shared/base.css" %}' in html
    if ("@page" not in html or "size: A4" not in html) and not includes_shared_css:
        raise HtmlValidationError("Generated HTML must include A4 @page print CSS.")

    soup = BeautifulSoup(html, "html.parser")
    for tag in soup.find_all(["img", "script", "link"]):
        attr = "href" if tag.name == "link" else "src"
        value = tag.get(attr)
        if isinstance(value, str) and value.startswith(("http://", "https://", "//")):
            raise HtmlValidationError("Generated HTML must not reference remote resources.")

    if soup.find("script"):
        raise HtmlValidationError("Generated HTML must not include script tags.")
