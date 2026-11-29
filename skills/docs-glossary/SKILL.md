---
name: docs-glossary
description: 领域术语管理。当用户讨论项目领域术语、概念定义或更新 GLOSSARY 时使用。
---

# GLOSSARY

作为项目领域词汇唯一来源（SSOT），只放术语定义，不放实现细节、spec 或草稿。

- 当场校准：用词与术语表冲突、含糊或与代码不一致时，当场指出并提议规范词，敲定后立刻写入
- 边界与代码核对：讨论概念关系时举边界例子（如整单取消对比部分取消），并对照代码核实定义是否矛盾
- 边界上下文：单业务域用 `docs/GLOSSARY.md`；多业务域用 `docs/GLOSSARY-MAP.md` 声明关系，各自放 `docs/<context>/GLOSSARY.md`
- 一词一义：同一概念选定唯一规范词，淘汰同义词记入「别叫」；定义 1 到 2 句只说是什么，不收 timeout、error 等通用词

```md
Order
客户提交的一次购买请求。
别叫：Purchase、transaction
```
