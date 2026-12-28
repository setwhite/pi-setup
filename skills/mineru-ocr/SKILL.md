---
name: mineru-ocr
description: Convert PDFs, Office documents, or images to Markdown with MinerU's online API. Use for scanned documents, complex layouts, tables, and formulas.
---

Get approval before uploading files, submitting URLs, installing `requests` temporarily, or incurring charges.

```bash
uv run --no-project --with requests python \
  "<skill-dir>/scripts/mineru_api.py" \
  "<file-or-url>" -o "<empty-output-dir>"
```

- Process one file or public URL per run, up to 200 MB and 200 pages.
- The token comes from `MINERU_API_TOKEN` or `<skill-dir>/token.txt`. Never expose it or signed URLs.
- `--pages` limits parsing, not access. To share only some pages, extract them locally first.
- If the submission status is unclear, don't resubmit. Check it with the `task_id` or `batch_id`.

Check that `full.md` contains the requested content, then return its path.
