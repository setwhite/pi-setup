---
name: mineru-ocr
description: 用 MinerU 在线将 PDF、Office 文件或图片转为 Markdown。
---

外发文件、费用和临时使用 requests 须获授权。单文件限 200 MB、200 页。
--pages 仍会上传整份文件。只获部分页面授权时，先在本地提取获准页面。

```bash
uv run --no-project --with requests python ./scripts/mineru_api.py "<文件或公开 URL>" -o "<新空目录>"
```

状态不明时不要重复提交。返回 full.md 路径并注明错漏。不要展示凭据或签名链接。
