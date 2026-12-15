---
name: coding
description: 用 Vertical Slice TDD 实现待办或轻量改动。
disable-model-invocation: true
---

# 开发

区分已有改动和本次范围。小改只需明确预期行为和验证命令。

- 有 todo：按 `../rules-project-docs/references/todo.md` 恢复。待验收项停止开发，缺有效报告时读 `../audit/SKILL.md`，契约冲突退回 `../plan/SKILL.md`
- 改模块边界、公开接口或并发状态前，读 `../rules-design/SKILL.md`
- 根因不明时只用 `../debug/SKILL.md` 诊断，定位后再修

## 测试纪律

- 黑盒测试：只测公开行为，不测私有方法或 mock 内部协作者。重构后按新边界组织测试
- 单测单契约：期望值取字面量、手算或规格，不复制实现算法
- 只在外部 API、时钟、随机和必要的 DB/FS 边界注入替身，优先轻量本地实现
- 回归测试：修复缺陷必须补回归用例，验证修复前失败、修复后通过。已有用例覆盖时复用

## Vertical Slice TDD

1. Red：一次测一个公开行为，确认失败原因符合预期。修缺陷用最小复现
2. Green：只实现足以通过测试的代码
3. Refactor：保持测试通过，改善设计

纯重构全程保持测试通过，缺覆盖先补 Characterization Test。纯文案只跑相关检查。
意外失败时，先分清环境问题、原有失败和新增回归。

## 收尾

检查暂存区和工作区，只清理本次残留。同步受影响的模块说明，新边界经用户确认后登记到 `docs/ARCHITECTURE.md`。

跑 QA。有 todo 时，逐条给出 AC 对应的命令和结果，由主会话更新状态。
