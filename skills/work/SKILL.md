---
name: work
disable-model-invocation: true
description: 从需求或中断点推进一项改动。
---

# 推进一项改动

只求方案、诊断或审查时，交付结果就停。

只说「继续」时，查分支、暂存区、工作区和 `docs/todos/`。先续做未完项，再选前置已完成的首项。归属不明先问。

有 todo 时按 `../rules-project-docs/references/todo.md` 恢复，复用有效证据。

## 按需读取，不重复加载

- 故障根因不明：`../debug/SKILL.md`。修复后转交付
- 契约未定、难回退或需分批交付：`../plan/SKILL.md`。已获授权且无新取舍时开发首项
- 目标明确：`../coding/SKILL.md`。小改不额外建文档
- 配置或补齐 QA：`../rules-qa/SKILL.md`。已有检查用项目命令
- 决策依赖外部事实或性能时，分别读 `../research/SKILL.md` 或 `../benchmark/SKILL.md`

## 交付

- 无 todo：复用本次 QA 结果。涉及共享状态、兼容性或不可逆变更时，按 `../review/SKILL.md` 补做审查
- 待验收且缺有效报告：按 `../audit/SKILL.md` 独立验收。退回开发只修失败项并复验，退回规划先解契约冲突
- 跳过检查或受阻时，说明缺口和恢复条件，不标完成。用户要求连续推进才领下一项
