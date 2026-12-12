---
name: docs-glossary
description: 领域术语。当用户讨论项目术语、界定领域概念或更新 GLOSSARY 时使用。
---

# GLOSSARY

术语表是领域定义的唯一来源（SSOT）。排除实现细节、规格、草稿和通用词。

- Bounded Context：单业务域用 `docs/GLOSSARY.md`。多业务域各用 `docs/<context>/GLOSSARY.md`，在 `docs/GLOSSARY-MAP.md` 标明关系
- 边界核对：用边界案例区分相近概念，对照代码和术语表。遇到冲突或歧义，提出规范词，确认后写入
- 一词一义：同域同概念只用一个规范词。定义限 1 到 2 句，同义词列入「别叫」

```md
Order
客户提交的一次购买请求。
别叫：Purchase、transaction
```
