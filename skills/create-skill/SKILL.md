---
name: create-skill
description: 创建、重组或诊断 Pi 技能。
disable-model-invocation: true
---

- 自动：在 description 写清适用请求，区分相近任务
- 手动：低频或需用户主动选择的技能，设 disable-model-invocation: true
- 正文只写选中后才需要的判断依据、命令和资源
- 资源路径以技能目录为准

用 /reload 检查加载结果和同名冲突。

验证自动选择时，在两个新会话分别发送典型请求和相近反例。
核对实际读取的 SKILL.md，不用显式调用代替。
