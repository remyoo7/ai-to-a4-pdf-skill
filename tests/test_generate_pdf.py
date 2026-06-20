import json
from pathlib import Path

import pytest

from ai_to_a4_pdf.cli import main
from ai_to_a4_pdf.document import load_document_data
from ai_to_a4_pdf.render import build_html, build_pdf
from ai_to_a4_pdf.security import OutputPathError, resolve_output_path

ROOT = Path(__file__).resolve().parents[1]


def test_load_document_data_supports_json_yaml_markdown_and_text(tmp_path):
    json_path = tmp_path / "input.json"
    yaml_path = tmp_path / "input.yaml"
    md_path = tmp_path / "input.md"
    txt_path = tmp_path / "input.txt"

    json_path.write_text(json.dumps({"title": "JSON Report"}), encoding="utf-8")
    yaml_path.write_text("title: YAML Report\nsections:\n  - heading: One\n", encoding="utf-8")
    md_path.write_text("# Markdown Report\n\nBody text", encoding="utf-8")
    txt_path.write_text("Plain text report", encoding="utf-8")

    assert load_document_data(json_path)["title"] == "JSON Report"
    assert load_document_data(yaml_path)["title"] == "YAML Report"
    assert load_document_data(md_path)["title"] == "Markdown Report"
    assert load_document_data(txt_path)["title"] == "Plain text report"


def test_resolve_output_path_rejects_path_traversal(tmp_path):
    output_root = tmp_path / "output"
    output_root.mkdir()

    with pytest.raises(OutputPathError):
        resolve_output_path("../escape.pdf", output_root)

    resolved = resolve_output_path("reports/report.pdf", output_root)

    assert resolved == output_root / "reports" / "report.pdf"


def test_build_html_escapes_untrusted_content():
    html = build_html(
        {
            "title": "<script>alert(1)</script>",
            "summary": "Use <strong>literal tags</strong>",
        },
        template_name="professional-report",
        project_root=ROOT,
    )

    assert "<script>" not in html
    assert "&lt;script&gt;" in html
    assert "size: A4" in html
    assert "counter(page)" in html


def test_build_pdf_writes_pdf_file(tmp_path):
    source = ROOT / "examples" / "professional-report" / "input.json"
    output = tmp_path / "report.pdf"

    build_pdf(source, "professional-report", output, project_root=ROOT)

    assert output.exists()
    assert output.read_bytes().startswith(b"%PDF")


def test_cli_build_command_creates_pdf(tmp_path):
    source = ROOT / "examples" / "quotation-comparison" / "input.json"
    output = tmp_path / "quotation.pdf"

    exit_code = main(["build", str(source), "--template", "quotation-comparison", "--output", str(output)])

    assert exit_code == 0
    assert output.exists()
