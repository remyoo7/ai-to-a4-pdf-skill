# Security and Privacy

This skill is designed for local processing by default. Quotations, tenders, contracts, financial records, resumes, and client documents may be confidential.

## Rules

- Never upload source documents externally without explicit approval.
- Never log secrets, tokens, passwords, or full private file contents.
- Use safe temporary directories and remove temporary files when practical.
- Sanitize filenames and reject path traversal.
- Escape untrusted content by default.
- Do not execute scripts embedded in input HTML.
- Do not allow arbitrary shell command execution through templates.
- Avoid remote resources during rendering.
- Do not commit real client data, credentials, or private attachments.

## Untrusted HTML

Rendering untrusted HTML can expose local files if resource URLs are allowed. Prefer structured input and generated templates. If raw HTML is unavoidable, inspect it first and remove remote links, scripts, forms, and unexpected local file references.
