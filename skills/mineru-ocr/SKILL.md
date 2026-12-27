---
name: mineru-ocr
description: 用 MinerU 在线把 PDF、Office 文件或图片解析为 Markdown。
---

## 授权范围
提交文件或 URL、付费和临时使用 requests 都须用户授权。
--pages 只限定解析范围，MinerU 仍能读取整份文件。
只获准上传部分页面时，先在本地提取，只提交提取件。

## 单文件解析
上限 200 MB、200 页。脚本优先读 MINERU_API_TOKEN，其次读技能目录的 token.txt。
不要展示凭据或签名链接。

```bash
uv run --no-project --with requests python \
  "<技能目录>/scripts/mineru_api.py" \
  "<本地文件或公开 URL>" -o "<新空目录>"
```

提交结果不明时不要重提。若已取得 task_id 或 batch_id，用它查询状态。
抽查 full.md 是否包含用户所需内容，再返回路径。
