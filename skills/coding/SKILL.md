---
name: coding
description: 用 Vertical Slice TDD 实现待办或轻量改动。
disable-model-invocation: true
---

# 开发

## 1. 选定切片

先区分已有改动与本次范围。小改直接确定预期行为和验证命令。

- 有 todo：读 `../rules-project-docs/references/todo.md`、绑定的 spec 和报告。待验收项交给 `audit`，契约冲突退回 `plan`
- 改模块、公开接口或并发状态前读 `../rules-design/SKILL.md`

## 2. 测试纪律

- 黑盒测试：只测公开行为，不测私有方法或 mock 内部协作者。重构后按新边界组织测试
- 单测单契约：期望值取字面量、手算或规格，不复制实现算法
- 只在外部 API、时钟、随机和必要的 DB/FS 边界注入替身，优先轻量本地实现

## 3. 红绿循环

- Vertical Slice TDD：一次一条测试，确认因预期原因失败，再实现到通过
- 缺陷：把复现转为回归用例。根因不明时读 `../debug/SKILL.md`
- 纯重构：缺覆盖先补特征测试，全程保持绿灯。纯文案只做相关检查
- 意外失败：区分环境、原有失败和新增回归，查明原因再继续

## 4. 收尾

检查暂存区和工作区，只清理本次残留。同步受影响的模块说明，新边界经用户确认后登记到 `docs/ARCHITECTURE.md`。

按影响范围跑 QA，逐条给出 AC 对应的命令与结果。更新当前 todo，交回调用方。
