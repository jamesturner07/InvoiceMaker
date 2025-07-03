# InvoiceMaker

Small solo project to draft, version, and export invoices from simple YAML/JSON files. Goal: a lightweight CLI that turns inputs into tidy PDFs/HTML without needing a full accounting suite.

Why: I kept copying old invoices, tweaking lines, and forgetting to update dates/totals. This repo aims to make that repeatable with templates and a couple of commands.

High-level
- Input: `invoices/*.yml` or `*.json`
- Template: `templates/default.html`
- Output: `dist/<invoice-id>.html` (PDF later)
- CLI: `inv` for generate, list, validate

Roadmap (rough)
1) Define schema and basic renderer
2) Add CLI subcommands
3) HTML template polish + totals/taxes
4) Export PDF via headless browser (optional)
5) Tests and a couple of sample invoices

License: MIT (see `LICENSE`).

Quick start
- `./inv list`
- `./inv validate invoices`
- `./inv generate invoices/sample.yml`

