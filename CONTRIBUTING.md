# Contributing

Thank you for considering a contribution.

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e ".[dev]"
pytest
ruff check .
```

Use fictional, non-confidential example data only. Do not commit real client documents, credentials, private tenders, or personal resumes.
