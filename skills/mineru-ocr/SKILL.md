---
name: mineru-ocr
description: Convert PDFs, Office documents, or images to Markdown with MinerU's online API. Use for scanned documents, complex layouts, tables, and formulas.
---

Get approval before you submit a file or URL. It goes to a third party.

```bash
uv run --no-project --with requests python \
  "<skill-dir>/scripts/mineru_api.py" \
  "<file-or-url>" -o "<empty-output-dir>"
```

- Process one file or public URL per run, up to 200 MB and 200 pages.
- MinerU often can't reach sites outside China. Download those files first.
- `--pages` limits parsing, not access. To share only some pages, extract them locally first.
- The token comes from `MINERU_API_TOKEN` or `<skill-dir>/token.txt`. Never expose it or signed URLs.
- If a run is interrupted, don't resubmit. Query the printed `task_id` or `batch_id` with the endpoints in the script.

Check that `full.md` contains the requested content, then return its path.
