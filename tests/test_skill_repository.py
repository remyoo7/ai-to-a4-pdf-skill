from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_required_repository_files_exist():
    required = [
        "SKILL.md",
        "README.md",
        "LICENSE",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        "SECURITY.md",
        "CITATION.cff",
        "pyproject.toml",
        "requirements.txt",
        "assets/banner.svg",
        "assets/workflow.svg",
        "assets/sample-preview.png",
        "references/document-design-guide.md",
        "references/print-css-guide.md",
        "references/supported-inputs.md",
        "references/troubleshooting.md",
        "references/security-and-privacy.md",
        "templates/professional-report/template.html",
        "templates/quotation-comparison/template.html",
        "templates/tender-evaluation/template.html",
        "templates/travel-booklet/template.html",
        "templates/presentation-handout/template.html",
        "templates/resume/template.html",
        "scripts/generate_pdf.py",
        "scripts/validate_html.py",
        "scripts/validate_skill.py",
        "scripts/check_environment.py",
        "scripts/create_sample_outputs.py",
    ]

    missing = [path for path in required if not (ROOT / path).exists()]

    assert missing == []


def test_skill_frontmatter_is_valid_and_discoverable():
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert text.startswith("---\n")
    _, raw_frontmatter, body = text.split("---", 2)
    frontmatter = yaml.safe_load(raw_frontmatter)

    assert frontmatter == {
        "name": "ai-to-a4-pdf",
        "description": frontmatter["description"],
    }
    assert frontmatter["description"].startswith("Use when")
    assert "A4 PDF" in frontmatter["description"]
    assert "quotation" in frontmatter["description"].lower()
    assert "WeasyPrint" in body
    assert "references/print-css-guide.md" in body


def test_github_workflows_are_present():
    workflows = {
        ".github/workflows/tests.yml",
        ".github/workflows/lint.yml",
        ".github/workflows/release.yml",
    }

    assert all((ROOT / path).exists() for path in workflows)
