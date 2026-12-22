---
name: mineru-ocr
description: 用 MinerU 把 PDF、Office 文件或图片转为 Markdown。
disable-model-invocation: true
---

- 外发文件、费用和临时使用 requests 须获授权
- --pages 仍会上传整份文件。仅获部分页面授权时，只上传本地提取的授权页
- 单文件限 200 MB、200 页
- 任务状态未知时禁止重复提交
- 禁止输出凭据和签名链接

脚本优先读 MINERU_API_TOKEN，备用凭据为技能目录的 token.txt。缺失时请用户到 https://mineru.net 申请并配置。

```bash
uv run --no-project --with requests python "<技能绝对路径>/scripts/mineru_api.py" "<文件或公开 URL>" -o "<新空目录>" [--pages 2,4-6]
```

返回 full.md 路径，标明可能影响原意的识别错误和缺失内容。
