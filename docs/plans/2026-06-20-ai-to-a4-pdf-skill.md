# AI to A4 PDF Skill Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a reusable Codex Agent Skill repository that converts structured content into print-ready A4 PDFs using local HTML, CSS, Jinja2, and WeasyPrint.

**Architecture:** The repository contains a lean `SKILL.md`, progressive reference files, reusable Jinja templates, a Python package under `src/ai_to_a4_pdf`, CLI wrapper scripts, examples, tests, and open-source project metadata. PDF generation flows from parsed input to normalized document data, template rendering, HTML validation, safe output path resolution, and WeasyPrint rendering.

**Tech Stack:** Python 3.11+, Jinja2, PyYAML, BeautifulSoup, WeasyPrint, pytest, Ruff, GitHub Actions.

### Task 1: Project Contract Tests

**Files:**
- Create: `tests/test_skill_repository.py`
- Create: `tests/test_generate_pdf.py`
- Create: `tests/test_validation.py`
- Create: `tests/test_templates.py`

**Step 1: Write failing tests**

Tests assert required files, valid `SKILL.md` frontmatter, supported input parsing, path traversal protection, HTML escaping, print CSS rules, template rendering, and CLI output behavior.

**Step 2: Verify RED**

Run: `.venv/bin/python -m pytest tests -q`
Expected: FAIL because `ai_to_a4_pdf` and repository files are missing.

### Task 2: Core Package and CLI

**Files:**
- Create: `src/ai_to_a4_pdf/__init__.py`
- Create: `src/ai_to_a4_pdf/cli.py`
- Create: `src/ai_to_a4_pdf/document.py`
- Create: `src/ai_to_a4_pdf/render.py`
- Create: `src/ai_to_a4_pdf/security.py`
- Create: `scripts/generate_pdf.py`
- Create: `scripts/validate_html.py`
- Create: `scripts/check_environment.py`
- Create: `scripts/validate_skill.py`
- Create: `scripts/create_sample_outputs.py`

**Step 1:** Implement only the functions needed to satisfy tests.

**Step 2:** Run focused tests until green.

### Task 3: Skill, References, Templates, Examples, and Docs

**Files:**
- Create required root docs, `SKILL.md`, reference docs, template HTML/CSS files, example inputs, and lightweight SVG assets.

**Step 1:** Keep `SKILL.md` concise and move detailed print/design/security guidance to `references/`.

**Step 2:** Ensure templates use shared semantic structure and local CSS only.

### Task 4: Quality and Publication Prep

**Files:**
- Create GitHub Actions, issue templates, dependency config, pre-commit config, license, changelog, citation, security docs.

**Step 1:** Run pytest, Ruff, validation scripts, and sample generation.

**Step 2:** Initialize git, review status, commit, and attempt publication only if `gh` authentication is valid.
