---
name: docs-commit
description: 代码提交。当用户要求提交代码或撰写 commit message 时使用。
---

# Commit 信息

遵循 Conventional Commits v1.0.0。

- 只写信息：按指定 diff 或暂存区写草稿，不改索引。无暂存时说明覆盖范围
- 提交：先看 `git status --short`。按逻辑变更分批暂存并核对完整 diff。保留无关暂存内容，无法安全隔离时先问

- Header：用祈使句，结尾不加句号。整行英文不超过 50 字符，中文不超过 30 字。可选 scope 用模块名
- Body：写清改动动机与背景（why），不复述 diff
- Footer：必带 `Co-Authored-By: pi <noreply@pi.dev>`

提交后报短哈希、主题和剩余改动。钩子失败时保留现场，报告原因，不绕过。
