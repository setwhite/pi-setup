---
name: docs-commit
description: 代码提交。当用户要求提交代码或撰写 commit message 时使用。
---

# Commit 信息

仓库提交惯例优先，缺省用 Conventional Commits v1.0.0。

- 只写信息：按指定 diff 或暂存区写草稿，不改索引。无暂存时说明覆盖范围
- 提交：先看 `git status --short`。按逻辑分批暂存，核对完整 diff。保留无关暂存，无法隔离时先问

Header 用祈使句，可选 scope 用模块名。Body 写动机，不复述 diff。末段保留 pi 的 Co-Authored-By 署名。

仅使用缺省规范时，在本 Skill 目录运行 `uv run --no-project python scripts/check_commit.py`，从标准输入传入全文。通过后再交付或提交。

提交后报短哈希、主题和剩余改动。钩子失败时保留现场，报告原因，不绕过。
