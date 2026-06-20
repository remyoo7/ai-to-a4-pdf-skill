from pathlib import Path

from ai_to_a4_pdf.render import build_html

ROOT = Path(__file__).resolve().parents[1]


def test_all_templates_render_with_minimal_data():
    templates = [
        "professional-report",
        "quotation-comparison",
        "tender-evaluation",
        "travel-booklet",
        "presentation-handout",
        "resume",
    ]

    for template in templates:
        html = build_html({"title": f"{template} Sample"}, template_name=template, project_root=ROOT)
        assert f"{template} Sample" in html
        assert "<main" in html
        assert "@page" in html


def test_print_css_contains_paged_media_controls():
    css = (ROOT / "templates" / "_shared" / "base.css").read_text(encoding="utf-8")
    required = [
        "@page",
        "size: A4",
        "counter(page)",
        "break-inside: avoid",
        "thead",
        "orphans",
        "widows",
    ]

    assert all(rule in css for rule in required)
