---
name: mineru-ocr
description: Convert PDFs, Office documents, or images to Markdown with MinerU's online API.
---

Get user approval for uploads, URL submissions, temporary use of `requests`, and any charges.

`--pages` limits parsing, not access. MinerU can read the whole document.
If the user approves only certain pages, extract them locally and upload just those pages.

Process one local file or public URL per run (max 200 MB, 200 pages).
The script reads `MINERU_API_TOKEN` or falls back to `<skill-dir>/token.txt`.
Never expose credentials or signed URLs.

```bash
uv run --no-project --with requests python \
  "<skill-dir>/scripts/mineru_api.py" \
  "<file-or-url>" -o "<empty-output-dir>"
```

If the submission status is unclear, don't resubmit. If you have a `task_id` or `batch_id`, use it to check progress.
Verify the requested content in `full.md` and return its path.
