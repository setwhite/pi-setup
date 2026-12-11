---
name: audit
description: 独立验收与对抗审查：逐条实跑验收标准、审查分支改动。
disable-model-invocation: true
---

# 独立验收与对抗审查

主会话派子代理隔离执行；已是子代理则直接执行。
任务中传入本 SKILL.md 绝对路径：
- 有 todo：传入 todo 路径、改动范围与输出路径 `docs/audit/`；正文落盘，只回路径与 3 行内摘要
- 无 todo：审查当前分支 diff 与工作区改动；直接输出报告，不落盘

只读边界：不改仓库源码与 `docs/todos/`；临时验证脚本放 `.tmp/`，跑完删除。

## 1. 验收标准（有 todo 时）

- 逐条实跑：每条 AC 跑对应命令或测试，不采信文档与转述
- 三态结论：通过、未通过（附命令、期望、实际）、无法判定（缺可执行检查或与标准脱节）
- 严守范围：只判已有 AC，不新增要求，不评 spec 优劣；超出规格或越过「不做的」的改动单列为范围蔓延

## 2. 对抗复现与安全前提

- 实跑举证：主动尝试打崩改动；只保留实跑复现的缺陷，未复现的风险一律丢弃
- 安全前提：改动涉及调用方、第三方库边界、协议格式或生命周期时序时，找出 1 个核心安全前提并实跑证明；无法证明标 `unproven`

## 3. 质量建议

跳过 QA 已覆盖项；每条写 `文件:行号 | 观察 | 依据`，仅供 `skill://plan` 拆前置重构，不影响验收结论。

- 仓库优先：项目规范允许的写法不报问题；代码坏味道只记建议
- 检查依据：`AGENTS.md`、`skill://rules-design`、`skill://rules-project-docs`、架构边界、状态隐患
- 坏味道清单：Duplicated Code、Speculative Generality、Mysterious Name、Primitive Obsession、Data Clumps、Feature Envy、Repeated Switches、Shotgun Surgery、Divergent Change、Middle Man

## 报告骨架

```md
结论：通过 / 退回开发 / 退回规划

## 验收

- AC1 通过：<实跑命令>
- AC2 未通过：<实跑命令>，期望 <X>，实际 <Y>
- 范围蔓延：<文件:行号>，<超出规格的改动>

## 实跑缺陷与安全前提

- 缺陷：<复现命令>，<实际输出与违背预期之处>
- 安全前提：<核心事实>，<实跑命令或 unproven>

## 质量建议

- <文件:行号> | <观察> | <依据>
```

收尾规则：
- 无 todo：省略「验收」节，结论用「通过 / 存在实跑缺陷」
- 有 todo 且通过：主代理经用户确认把 todo 改为 `[x]`，提示 `skill://docs-commit`
- 有 AC 未通过或存在实跑缺陷：结论记「退回开发」，提示 `skill://coding` 或 `skill://plan`
