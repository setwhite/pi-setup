---
name: create-skills
description: 创建、合并、精简或验证 Agent Skill。
---

- 从 prompt 和案例中提炼可复用的判断依据
- 只保留影响决策或交付的内容。同一原则只写一次
- 只在影响正确性时规定方法或顺序
- description 写适用请求。手动技能设 `disable-model-invocation: true`
- references/ 存参考资料，注明适用条件
- scripts/ 存自动检查，注明命令和通过条件

合并和验证见 ./references/validation.md。
