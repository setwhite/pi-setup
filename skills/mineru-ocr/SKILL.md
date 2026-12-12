---
name: mineru-ocr
description: 文档解析。当用户要求解析 PDF、提取 Office 文档（docx/xlsx/pptx）、对图片做 OCR 或使用 MinerU 时使用。
---

# MinerU 解析

向外部服务 MinerU 提交非公开文件或受限链接前，先征得用户同意。

```bash
uv run --no-project --with requests python "<本 skill 目录>/scripts/mineru_api.py" "<输入路径或 URL>" [-o "<输出目录>"] [--pages 2,4-6]
```

用脚本绝对路径。成功后返回 `full.md` 路径。

- 鉴权：优先用 `MINERU_API_TOKEN`，未设置时读本 skill 目录的 `token.txt`。缺少凭据时提示去 https://mineru.net 申请。令牌不回显、不提交、不打包
- 上限：单文件 200 MB、200 页。超限时先拆分文件
- 网络：GitHub、AWS 等海外直链易超时，先下载再传本地路径
