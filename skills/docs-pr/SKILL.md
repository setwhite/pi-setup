---
name: docs-pr
description: PR 描述。当用户要求起草或改写 PR 标题、正文时使用。
---

# PR 描述

仓库模板和惯例优先，否则按需使用以下结构。

从目标分支的 merge base 核对 PR 差异，排除未提交改动。只要求文案时交付草稿。

对照同一场景的前后行为，复用匹配当前版本的证据，未实跑标 `unproven`。纯重构说明不变的契约。区分代码回滚与数据恢复。

```markdown
## Summary

<变化与动机>

## Evidence

- Before: <原行为与证据>
- After: <当前行为与证据>

## Merge Danger

- Reversibility: Two-way door（可回滚） / One-way door（不可逆，附原因）
- Blast Radius: <影响范围；非局部改动附安全前提和实跑证据>
```
