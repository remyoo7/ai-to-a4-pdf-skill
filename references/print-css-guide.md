# Print CSS Guide

WeasyPrint is the primary renderer. Use standards-oriented paged media CSS and keep the HTML free of JavaScript.

## Required Rules

```css
@page {
  size: A4;
  margin: 18mm 16mm 20mm;
  @bottom-center {
    content: "Page " counter(page) " of " counter(pages);
  }
}

thead { display: table-header-group; }
tfoot { display: table-footer-group; }
tr, td, th, .panel { break-inside: avoid; }
h1, h2, h3 { break-after: avoid; }
body { orphans: 3; widows: 3; }
```

## Wide Tables

Use shorter headers, smaller table text, `overflow-wrap: anywhere`, and landscape pages only when needed. If a comparison matrix is too dense, split it into commercial, scope, exclusions, and risk tables.

## Common Checks

- A4 size is present in final rendered HTML.
- No remote `img`, `script`, or stylesheet resources.
- Header/footer text does not overlap body content.
- Long URLs and unbroken words wrap.
- Table headers repeat across pages.
