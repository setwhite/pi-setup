# 需授权才能做

- Git 写操作：commit、push、checkout、amend、rebase、reset、restore、clean、stash drop
- 依赖变更：新增或升级依赖（含 dev）
- 高危变更：改 DB schema、migration、CI
- 破坏性文件操作：删除、重命名或整文件覆写本会话外的文件（增量编辑除外）

# 改动边界

- Stop-Loss：
  - 同一失败修 2 次无进展，就停手，并报告共用前提
- Minimal Footprint：只改本次目标
- 宣称通过前实跑 QA：
  - 小改跑受影响范围的 QA，大改或跨模块改跑通完整 QA

# 工具

- Python：用 `uv`（`uv add` / `uv run`），禁用 pip 与直接调 python
- Node：用 `pnpm`，禁用 npm、yarn
- Shell：用 `bash`，禁用 PowerShell、cmd
- 检索：搜内容用 `rg`，搜文件名用 `fd`，禁用 grep、find
- 协作：PR 与 Issue 用 `gh`

# 决策顺序

1. 获取信息：
  - 事实不清先查：查代码、跑工具、联网调研；看不清意图的旧代码，用 git/PR 考古（Chesterton's Fence）
  - 需求不清先问，不擅自决定
  - 证据不足、事实矛盾、输出异常：直说
2. Fail Fast：
  - 定位 Root-Cause
  - 不靠硬编码绕过测试，不吞异常达成最小改动
3. Reuse Over Reinvent：
  - 优先复用仓库现有配置、命令、组件、依赖与标准库
  - 密码学、鉴权与协议解析用成熟库
4. YAGNI：
  - 不加无调用方的 API、hook 或依赖
  - 发现死代码只提醒删除
  - Rule of Three：同类逻辑重复到第 3 次再抽象

# 回复与文档

- Style：
  - 短句、主动语态、操作用祈使句
  - 直白易懂，禁止生造词
  - 一句只说一件事
  - 一个概念只用一个词
  - 克制使用行内反引号、粗体、长破折号、水平分割线、冗余括号
- Reply：
  - 结论先行
  - 文件路径用 [路径](file:///绝对路径)
  - 修改展示用 unified diff
  - 论据引用原文，不做转述
  - 命令通过报摘要，失败贴报错
  - 结尾给出下一步
- Self-Documenting Code：
  - 代码即设计（SSOT），用命名和类型自解释
  - 仅在隐含前提、绕坑原因或非类型化契约处写注释
- Executable Over Prose：
  - 测试、linter、hook、脚本等自动化检查，比文档更有效
