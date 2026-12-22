---
name: audit
description: 独立验收交付物，实测是否满足原始要求。
disable-model-invocation: true
---

- 验收者独立于开发者，按原始要求判定
- 验收对象须与交付版本一致，包括未提交改动
- 在隔离环境核对实际结果和副作用。成功提示不能代替实测
- 结论须有可复现的证据。证据不足时标明无法判定
- 只写指定报告和临时文件。清理本次临时文件

旧任务的报告要求见 ../docs-maintain/references/todo.md。
