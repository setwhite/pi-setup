---
name: docs-readme
description: 验证 README 能否让新用户完成首次使用。
disable-model-invocation: true
---

- 新用户应能在干净环境中按文档操作，判断是否成功
- 标明适用条件和未测步骤
- 不同语言版本应给出一致的操作和预期结果

采用个人双语模板时，在技能目录检查：

```bash
uv run --no-project python ./scripts/check_readme.py "<项目根目录>/README.md" "<项目根目录>/README.zh-CN.md"
```
