---
name: rules-qa
disable-model-invocation: true
description: 配置或补齐项目 QA。
---

# QA

跑 QA 用项目命令。配置时优先复用已有工具，缺项再从下列工具中选。

- Python：
  - 用 `uv run` 依次执行 `ruff check`、`ruff format --check`、`basedpyright`、`pytest`
- Node：
  - 用 `pnpm exec` 依次执行 `biome check`、`tsc --noEmit`、`vitest run`
  - 涉及打包或入口变更补跑 `pnpm build`
- 按需补充：
  - 死代码：Python 用 `vulture`，Node 用 `knip`
  - 架构边界：用测试检查依赖方向
  - 统一入口：用 `just` 串联检查，失败返回非零退出码

交付可复用的 QA 命令，列明未配置或未运行的检查。
