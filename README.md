# AI to A4 PDF

![AI to A4 PDF banner](assets/banner.svg)

[![Tests](https://github.com/remyoo7/ai-to-a4-pdf-skill/actions/workflows/tests.yml/badge.svg)](https://github.com/remyoo7/ai-to-a4-pdf-skill/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A reusable Codex Agent Skill that converts reports, quotations, spreadsheets, itineraries, presentations, and structured content into professional print-ready A4 PDFs using HTML, CSS, and WeasyPrint.

AI can already research, analyse, and write the content. This skill completes the final mile by turning that content into a polished, printable document.

简体中文简介：这个 Codex Skill 帮助你把 AI 内容、报价比较、投标评估、行程和报告转换成专业 A4 PDF，并默认在本地处理文件。

## Before and After

Old workflow: AI content -> copy into Word or Excel -> manual formatting -> page-break fixes -> PDF export.

New workflow: source content -> structured HTML/CSS -> A4 pagination -> print-ready PDF.

## Features

- Codex `SKILL.md` with progressive references.
- Python CLI and script entry points.
- JSON, YAML, Markdown, and plain text input support.
- Jinja2 templates for reports, quotation comparisons, tender evaluation, travel booklets, presentation handouts, and resumes.
- WeasyPrint A4 rendering with local CSS.
- Page numbers, covers, repeating table headers, wrapped long text, and controlled page breaks.
- Local-first security guidance for confidential documents.

## Demo Preview

![Sample preview](assets/sample-preview.png)

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

WeasyPrint may require platform libraries on some systems. See the official WeasyPrint installation guide if dependency installation succeeds but rendering fails.

## Quick Start

```bash
python scripts/generate_pdf.py \
  --input examples/professional-report/input.json \
  --template professional-report \
  --output output/report.pdf
```

After editable install:

```bash
ai-to-a4-pdf build examples/quotation-comparison/input.json \
  --template quotation-comparison \
  --output output/quotation.pdf
```

## Codex Skill Installation

Copy this repository folder into your Codex skills directory or reference it from your local skill marketplace. The skill trigger is defined in `SKILL.md`.

## Template Gallery

- `professional-report`
- `quotation-comparison`
- `tender-evaluation`
- `travel-booklet`
- `presentation-handout`
- `resume`

## Project Structure

```text
SKILL.md
src/ai_to_a4_pdf/
templates/
references/
examples/
scripts/
tests/
assets/
```

## Privacy

The tool operates locally by default. Do not upload quotations, tenders, contracts, financial documents, resumes, or client files to external services without explicit approval.

## Troubleshooting

Run:

```bash
python scripts/check_environment.py
python scripts/validate_skill.py
```

For PDF layout issues, see `references/troubleshooting.md`.

## Roadmap

- Add richer spreadsheet ingestion.
- Add optional table of contents generation from rendered headings.
- Add more business and academic templates.

## Contributing

Issues and pull requests are welcome. See `CONTRIBUTING.md`.

## License

MIT. See `LICENSE`.

If this project saves you from repetitive Word formatting, consider giving it a star.
