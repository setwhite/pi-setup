---
name: rules-project-docs
disable-model-invocation: true
description: 确定项目文档归属和任务状态。
---

# 项目文档规则

按需建文件。重复内容改为链接，不维护子目录 README 索引。现状以代码为准，验收标准以 spec 为准。两者冲突时报告差异。

## 目录与归属（SSOT）

- 代码与可执行检查：行为、签名、默认值、错误、目录布局、依赖约束
- `docs/ARCHITECTURE.md`：模块职责、核心不变量与测试边界（seam）清单
- `docs/modules/<module>.md`：模块用法与非显而易见的取舍
- `docs/GLOSSARY.md`：领域术语；多业务域见 `../docs-glossary/SKILL.md`
- `docs/adr/`：难回退的选型与取舍记录（ADR）
- `docs/specs/`：本轮规格与验收标准（AC）
- `docs/todos/<id>.md`：一个可独立验收的切片及其进度
- `docs/audit/<id>.md`：同名 todo 最近一次独立验收的范围、证据和结论
- `docs/research/`：外部事实与调研结论

进度只记在 todo。创建、恢复或验收任务时读 `references/todo.md`。
