---
name: research
description: 独立核实外部事实，为技术选型提供依据。
disable-model-invocation: true
---

# 技术调研

- 单点核实：查官方文档、源码、标准或实测 API。注明适用版本，附链接或 `路径:行号`，默认不落盘
- 选型：先定淘汰条件，同场景对比。耗时且独立的问题可并行派发，传本文件绝对路径、问题与背景。子代理只回证据和缺口
- 社区经验：查高频 Issue、Reddit、`linux.do` 和 Hacker News（见 `references/hackernews.md`）。二手说法只作线索
- 选型或要求保存时，主会话写入 `docs/research/<文件名>.md`。列推荐理由、取舍与可推翻结论的证据，回复路径和 3 行内摘要

```md
## 结论

## 依据

## 未决
```
