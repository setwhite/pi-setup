---
name: research
description: 独立技术调研：选型对比、核实外部事实、产出结论文档。
disable-model-invocation: true
---

# 技术调研

只在选型未定或结论依赖外部事实时运行，结果写入 `docs/research/`。

- 派发：主会话派子代理隔离调研（已是子代理则直接执行）；task 传入本 SKILL.md 绝对路径、调研问题、必要项目背景与输出路径 `docs/research/<文件名>.md`，要求正文落盘，只回路径与 3 行内摘要
- 一手信源：优先官方文档、源码、标准规范与实测 API 响应；每条结论附链接或 `路径:行号`
- 社区经验：真实踩坑查 Reddit、`linux.do`（带域名）与 Hacker News（见 `references/hackernews.md`）；二手博客只作线索；选开源项目查维护活跃度与高频 Issue

```md
## 结论

## 依据

## 未决
```
