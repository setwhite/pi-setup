---
name: docs-commit
description: 起草提交信息或提交指定改动。
---

- 起草时只读指定 diff 或暂存内容
- 提交信息说明实际改动和目的
- 保留无关改动及其暂存状态。无法安全隔离时请用户确认范围
- 钩子失败时保留现场。提交成功时返回短哈希和剩余改动

仓库规范优先。默认用 Conventional Commits。末段署名：

```text
Co-Authored-By: pi <noreply@pi.dev>
```

默认规范须通过以下校验。在技能目录从标准输入传入全文：

```bash
uv run --no-project python ./scripts/check_commit.py
```
