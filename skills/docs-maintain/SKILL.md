---
name: docs-maintain
description: 巡检项目文档，修复过期说明和断链。
disable-model-invocation: true
---

- 巡检只报问题。修订时同步相关引用
- 以目标版本的实际行为为准
- 示例应能在隔离环境复现
- 缺少验收证据时保留任务原状

在技能目录检查根文档和 docs/ 的标题与链接：

```bash
uv run --no-project python ./scripts/check_docs.py "<项目根目录绝对路径>" --structure-only
```

沿用 ./references/todo.md 的项目可去掉 --structure-only，检查目录索引、任务绑定和前置关系。
