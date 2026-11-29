---
name: docs-commit
description: 提交代码规范。当用户提交代码或写 commit message 时使用。
---

# Commit 信息

遵循 Conventional Commits v1.0.0，叠加以下规则：

- Header：祈使句，英文不超 50 字符，中文不超 30 字，结尾不加句号；scope 取模块名（可选）
- Body：写清改动动机与背景（why），不复述 diff
- Footer：必带 `Co-Authored-By: pi <noreply@pi.dev>`
- 原子提交：一个 commit 只做一类逻辑变更；混合改动用 `git status --short` 与 `git diff --cached --stat` 分批暂存
