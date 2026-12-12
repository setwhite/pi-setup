---
name: plan
description: 明确目标，拆解可独立验收的改动。
disable-model-invocation: true
---

# 前置规划

读入口、调用方、测试和现有计划。用一个例子说明现状、目标和不变项。只做规划；由 `work` 调用时返回首个可执行切片。

## 1. 澄清

- 先查证关键假设。只问影响契约、成本或可逆性的问题，合并独立问题，给推荐方案和代价
- 新术语按 `../docs-glossary/SKILL.md` 处理。未决项只阻塞依赖它的切片

## 2. 架构与 Seam（结构变化时）

- 按 `../rules-design/SKILL.md` 梳理调用链、状态归属和兼容边界。用架构测试约束依赖方向
- Design It Twice：核心接口难定时，比较 2 到 3 个方案的简洁度与改动范围
- Seam：选能稳定观察结果的公开边界。新边界先写入 spec，落地后再登记

## 3. 交付

- 一次能交付且无需落盘：回复目标、范围和验收方式，到此结束
- 分批交付、跨会话接续或需落盘：读 `references/planning.md`，按需写 ADR、spec 和 todo
- Tracer Bullet：先做能暴露最大风险的端到端切片，只拆必要的前置重构
- Expand-Contract：共享契约先兼容新旧版本，分批迁移并保持测试通过，最后移除旧版
