---
name: create-skills
description: 技能设计。当用户要求新建、精简或重构 Agent Skill 时使用。
---

# 创建与优化 Skill

- 新建：先看相邻 Skill。只补模型默认做不到、可跨会话复用的重复流程
- 优化：读正文、脚本和调用方，用真实请求定位误触发、遗漏或重复。保留命令名和个人硬规则，合并前处理引用和专属资源
- 自动触发：description 写清任务和适用请求，区分相近意图
- 手动或按需加载：多步、高成本流程设 `disable-model-invocation: true`。上游调度时，由上游注明加载条件

## 正文

- 写决策、例外、完成和停止条件。交接只写输入、结果和边界
- 用 TDD、YAGNI 等成熟术语，不重复解释常识、字段和默认值
- Progressive Disclosure：少用的分支和长模板放到 `references/`，写明读取条件
- 优先复用已有检查。新脚本配正反例，正文只写命令和通过条件

按 `references/validation.md` 验证，用户要求只改或跳过验证时除外。
