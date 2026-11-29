---
name: rules-qa
description: 项目 QA 规范。当新项目配置 QA 或老项目补齐 QA 时使用。
---

# QA

- Python：
  - `uv run` 跑 ruff check、ruff format --check、basedpyright、pytest
- Node：
  - `pnpm exec` 跑 biome check、tsc --noEmit、vitest run
  - 涉及打包或入口变更补跑 `pnpm build`
- 按需补充：
  - 死代码检查用 `vulture` 或 `knip`
  - 架构依赖方向用测试检查
  - 统一入口用 `just`
  - 缺少 QA 配置时提醒用户
