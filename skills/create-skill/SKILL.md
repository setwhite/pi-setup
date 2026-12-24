---
name: create-skill
description: 创建、整理或排查 Pi 技能。
disable-model-invocation: true
---

项目资料足够时，不新增技能。正文只补必要的判断依据、命令和资源。路径相对技能目录。

- 自动：用户说出目标就能判断是否适用。在 description 写清适用请求
- 手动：低频或需主动切换的任务。设 disable-model-invocation: true，由用户调用 /skill:<name>

- 加载：运行 /reload，核对列表和冲突。漏载时检查项目信任和技能目录
- 自动选择：用两个新会话分别测试典型请求和相近反例。核对实际读取的 SKILL.md
- 效果：用新任务对比有无技能时的结果、额外操作和用户介入次数。没有改善就考虑删除
