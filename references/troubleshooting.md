# Troubleshooting

## WeasyPrint Is Missing

Install Python dependencies:

```bash
pip install -r requirements.txt
```

On some systems, WeasyPrint may also need platform libraries for fonts and image rendering. Check the official WeasyPrint installation guide for the operating system.

## Blank Pages

Look for unnecessary `break-before: page`, oversized cover content, or tables/images taller than the printable page.

## Clipped Text

Use normal flow layout instead of fixed heights. Add `overflow-wrap: anywhere` to tables and URL-heavy content.

## Broken Tables

Split wide matrices, shorten headers, repeat `thead`, and use `break-inside: avoid` for rows.

## Poor Page Breaks

Keep headings and their first paragraph together. Move optional images or appendices to a new page when needed.
