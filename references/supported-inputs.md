# Supported Inputs

The scripts support:

- JSON (`.json`) for structured reports and examples.
- YAML (`.yaml`, `.yml`) for human-editable structured content.
- Markdown (`.md`, `.markdown`) for AI-written drafts.
- Plain text (`.txt`) for simple conversion.
- Local images referenced from HTML or structured data, provided they remain within the project or approved source directories.

Preferred structured fields:

```json
{
  "title": "Report title",
  "summary": "Executive summary",
  "prepared_for": "Client",
  "prepared_by": "Consultant",
  "sections": [{"heading": "Scope", "body": "Details"}],
  "tables": [{"title": "Comparison", "headers": ["A", "B"], "rows": [["1", "2"]]}],
  "findings": ["Finding"],
  "recommendations": ["Recommendation"],
  "appendices": [{"heading": "Appendix A", "body": "Details"}]
}
```

Do not assume missing prices, scores, supplier qualifications, itinerary details, or personal information. Mark gaps clearly.
