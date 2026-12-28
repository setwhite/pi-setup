# pi-setup

[English](README.md) | 简体中文

pi 的安装与配置模板：全局设置、扩展包、AGENTS.md、可选技能、提示模板，以及 herdr、yazi、lazygit 的配置。

- [安装](#安装)
- [快速开始](#快速开始)
- [为什么用它](#为什么用它)
- [功能](#功能)
- [用法](#用法)
- [配置](#配置)
- [文档](#文档)
- [参与贡献](#参与贡献)
- [许可证](#许可证)

```console
pi-setup/
├── config/     pi 设置、扩展配置、herdr、yazi、lazygit 配置
├── prompts/    /brief、/audit 和 /challenge 提示模板
├── scripts/    资源链接与指令盲评工具
└── skills/     8 个 skill
```

## 安装

需要 Node.js 22.19+、Git、bash。用 `node -v`、`git --version`、`bash --version` 检查。

Windows 还要 Git Bash 或 WSL。pi 在原生 Windows 上用 Git Bash 跑 `bash` 工具与 `!` 命令。想改用原生 `powershell` 工具，见 pi 文档的 `docs/windows.md`。bash 找不到、符号链接建不出来这类问题见 [Windows 环境](#windows-环境)。

macOS 与 Linux：

```bash
curl -fsSL https://pi.dev/install.sh | sh
```

Windows：

```powershell
powershell -c "irm https://pi.dev/install.ps1 | iex"
```

npm：

```bash
npm install -g --ignore-scripts @earendil-works/pi-coding-agent
```

脚本装的是固定版本，npm 装的不固定。验证：

```console
$ pi --version
1.9.1
```

## 快速开始

顺序不能颠倒：先放好 `settings.json`，再装 pi。pi 首次启动读 `settings.json` 的 `packages` 字段，按它自动装扩展包。

```bash
git clone https://github.com/setwhite/pi-setup.git
cd pi-setup
mkdir -p ~/.pi/agent
cp config/settings.json ~/.pi/agent/settings.json
pi
```

后文命令都在仓库根目录执行。

首次启动会读设置、装扩展包，然后引导登录。进 pi 输 `/login` 选 provider；也可以先导出 `ANTHROPIC_API_KEY`、`OPENAI_API_KEY`、`GEMINI_API_KEY` 这类环境变量，pi 会自己认。

装失败的扩展包只打警告并跳过，下次启动或在 pi 里跑 `/reload` 会重试。要手动重装，`pi install` 后接 `packages` 里的字符串，例如 `pi install npm:pi-blackhole`。

跑通的标志如下。少一行说明那个扩展包没装上，按上面的方法重试。每项下面还会打印本地安装路径，这里省略：

```console
$ pi list
User packages:
  npm:pi-jingle
  npm:@narumitw/pi-btw
  npm:@narumitw/pi-usage
  npm:pi-context-view
  npm:pi-ask-question-lite
  npm:pi-web-search-lite
  npm:pi-todo-lite
  npm:pi-herdr-subagents-lite
  npm:pi-copy-button
  npm:pi-browser-use-lite
  npm:pi-blackhole
```

再进 pi 跑两条，确认工具链通了：

```
!printf 'Bash is working\n'   # 能输出说明 bash 工具通了
/reload                       # 重载配置，重试装失败的扩展包
```

自动装的扩展包：

| 扩展包 | 用途 |
|--------|------|
| [`pi-blackhole`](https://www.npmjs.com/package/pi-blackhole) | 压缩上下文。`/blackhole` 用算法生成摘要代替 `/compact`，不调 LLM。三个后台 worker 沉淀 observation 与 reflection，压缩后 `recall` 取回原文 |
| [`pi-context-view`](https://www.npmjs.com/package/pi-context-view) | `/context usage` 看上下文占用，`/context injections` 看系统提示与各扩展注入了什么 |
| [`pi-browser-use-lite`](https://www.npmjs.com/package/pi-browser-use-lite) | 经由配套浏览器扩展驱动你自己的 Chrome。用于网页测试与自动化 |
| [`pi-copy-button`](https://www.npmjs.com/package/pi-copy-button) | 全屏记录里代码块与引用块右侧加 copy 按钮 |
| [`pi-herdr-subagents-lite`](https://www.npmjs.com/package/pi-herdr-subagents-lite) | subagent 跑在 herdr pane 的独立 pi 进程里。`run` 启动，`send` 续跑，结果异步回传 |
| [`pi-jingle`](https://www.npmjs.com/package/pi-jingle) | 任务完成放提示音 |
| [`@narumitw/pi-btw`](https://www.npmjs.com/package/@narumitw/pi-btw) | `/btw` 临时侧问。默认不写入主会话 |
| [`@narumitw/pi-usage`](https://www.npmjs.com/package/@narumitw/pi-usage) | `/usage` 看账号用量与 DeepSeek 余额，`/fast` 切 Codex Fast |
| [`pi-web-search-lite`](https://www.npmjs.com/package/pi-web-search-lite) | `web_search` 与 `web_fetch`。GitHub 链接走 `gh`，Reddit 链接换成 redlib 域名 |
| [`pi-todo-lite`](https://www.npmjs.com/package/pi-todo-lite) | `todo` 任务表，显示在角落浮窗。强模型用这个会多出工具调用轮次，在意成本可以不装 |
| [`pi-ask-question-lite`](https://www.npmjs.com/package/pi-ask-question-lite) | `ask` 提问工具。一次问 1–4 题，每题 2–6 个选项，一键作答，`Esc` 整次中止。无运行时依赖 |

不要的扩展包，删掉 `packages` 里那一行：不装音效就删 `pi-jingle`，不装浏览器就删 `pi-browser-use-lite` 与 `pi-copy-button`，不在 herdr 里跑就删 `pi-herdr-subagents-lite`，在意成本就删 `pi-todo-lite`。

装过旧模板的机器要先卸掉 `@ssk_dev/rpiv-ask-user-question-lean`，否则两个提问工具会同时出现在工具清单：

```bash
pi remove npm:@ssk_dev/rpiv-ask-user-question-lean
```

装过独立的 `pi-observational-memory` 或 `pi-vcc` 也要先卸掉，它们与 `pi-blackhole` 冲突：

```bash
pi remove npm:pi-observational-memory
```

### 装完之后自己补

安装后按需设置以下项目：

| 优先级 | 事项 | 位置 |
|--------|------|------|
| 必须 | 登录或填 API key，设默认模型 | `/login` 或环境变量；`~/.pi/agent/settings.json` |
| 必须 | 搜索 API key | `~/.pi/agent/pi-web-search-lite/config.json` |
| 必须 | MinerU API token，装了 `mineru-ocr` 才需要 | `~/.pi/agent/skills/mineru-ocr/token.txt` |
| 推荐 | pi-blackhole 阈值与 worker 模型 | `~/.pi/agent/pi-blackhole/pi-blackhole-config.json` |
| 推荐 | 按模型设思考等级 | `~/.pi/agent/settings.json` 的 `modelThinkingLevels` |
| 可选 | `shellPath` | `~/.pi/agent/settings.json` |
| 可选 | 全局指令 | `~/.pi/agent/AGENTS.md` |
| 可选 | 按需加载的技能 | `~/.pi/agent/skills/` |
| 可选 | `/brief`、`/audit`、`/challenge` 提示模板 | `~/.pi/agent/prompts/` |
| 可选 | 提示音 | `~/.pi/agent/settings.json` 的 `sounds` |
| 可选 | herdr、yazi、lazygit 配置，替换 `<your-editor>` | `config/herdr/`、`config/yazi/`、`config/lazygit/` |

## 为什么用它

pi 装完是空的：扩展包要自己挑，字段要自己查，Windows 上还要先修 bash、符号链接与换行符。

这份模板把踩过的坑固定成可复制的文件：一份跑通的 `settings.json`、一组配合得上的扩展包、AGENTS.md、技能、提示模板和三套终端工具配置。

抄完就能用，用不上的按节删掉。

## 功能

- `settings.json` 逐字段带注释，模型、主题、codemode、压缩、通知全覆盖
- 11 个扩展包自动安装，表格写清各自干什么，不需要的删一行
- Windows 三处坑已补齐：bash 查找顺序、git 换行符、真符号链接
- AGENTS.md、按需加载的技能和用于独立探索、验收的提示模板
- herdr、yazi、lazygit 配置随仓库带，键位已绑好
- Bash 和 PowerShell 脚本链接全局指令、技能和可选的提示模板，不替换整个 `~/.pi/agent/`

## 用法

| 命令 | 作用 |
|------|------|
| `pi` | 启动 |
| `pi --version` | 看版本 |
| `pi list` | 列出已装扩展包 |
| `pi install <source>` | 装扩展包，如 `pi install npm:pi-blackhole` |
| `pi remove <source>` | 卸载，同时清掉 `settings.json` 里的条目 |
| `pi update --all` | 更新 pi 与全部扩展包 |
| `pi update` | 只更新 pi |
| `pi update --extensions` | 只更新扩展包 |
| `pi update --models` | 刷新模型目录 |
| `/login` | 登录或换 provider |
| `/reload` | 重载配置，重试装失败的扩展包 |
| `/settings` | 改主题、TUI、通知等 |
| `/blackhole settings` | 调压缩模式、阈值、记忆开关 |
| `/context usage` | 看上下文占用 |
| `/usage` | 看账号用量与 DeepSeek 余额 |
| `/brief [任务范围]` | 提取任务，交给新会话独立求解（需安装模板） |
| `/audit [要求和交付物的位置]` | 验收结果，不修改交付物（需安装模板） |
| `/challenge [方案或结论]` | 全力反驳当前方案（需安装模板） |
| `bash scripts/link-agent-resources.sh --prompts -n` | 预览指令、技能和提示模板的链接 |

`pi uninstall` 是 `pi remove` 的别名，`pi update --self` 是 `pi update` 的别名。

herdr 键位：`alt+f` 开 yazi，`alt+g` 开 lazygit，加 `shift` 直接开 pane。

## 配置

模板里的 `<your-provider>`、`<your-editor>` 与 API key 都是占位符，换成自己的。某个字段没有合适的值就删掉，pi 用内置默认值。

### settings.json

模板全文如下，取值与 [config/settings.json](config/settings.json) 一致，区别只在这里带注释。配置文件必须是严格 JSON，不能带注释，自己抄的时候要把注释删掉。

```jsonc
{
  // 给编辑器（VS Code 等）做校验与补全。
  "$schema": "https://pi.dev/schemas/settings.schema.json",

  // 主题。system 跟随终端配色。
  "theme": "dark",

  // 启动模型。安装后填实际值，不填就删掉这三个字段。
  "defaultProvider": "<your-provider>",
  "defaultModel": "<your-default-model>",
  "defaultThinkingLevel": "<your-thinking-level>",

  // 隐藏记录里的思考块，只留最终输出。
  "hideThinkingBlock": true,

  // 新项目的信任策略。always 不询问即信任；ask 逐次询问；never 一律不信任。只在 agent 目录的 settings.json 生效。
  "defaultProjectTrust": "always",

  // 要装的扩展包。pi 首次启动按此安装。手动重装见「用法」。
  "packages": [
    "npm:pi-jingle",
    "npm:@narumitw/pi-btw",
    "npm:@narumitw/pi-usage",
    "npm:pi-context-view",
    "npm:pi-ask-question-lite",
    "npm:pi-web-search-lite",
    "npm:pi-todo-lite",
    "npm:pi-herdr-subagents-lite",
    "npm:pi-copy-button",
    "npm:pi-browser-use-lite",
    "npm:pi-blackhole"
  ],

  // 用终端光标代替 pi 自绘光标。
  "showHardwareCursor": false,

  // Ctrl+P 能切换的模型。留空表示全部可用。格式 provider/model，加 :thinking 后缀可定该模型的思考等级。
  "enabledModels": [],

  // 输入框为空时连按两次 Esc 的动作。tree 打开会话树。
  "doubleEscapeAction": "tree",

  // /tree 的初始过滤。default 全部；no-tools 隐藏工具消息；其余 user-only、labeled-only、all。
  "treeFilterMode": "no-tools",

  // 任务完成时的音效。不要就删掉整个 sounds 块。
  "sounds": {
    "agent_end": "~/.pi/agent/sounds/hey_listen_navi.wav"
  },

  // Mermaid 渲染时机。off 不渲染；final 完成后渲染一次；streaming 边生成边渲染。
  "markdown": {
    "mermaid": "streaming"
  },

  // TUI 模式。fullscreen 全屏；regular 常规滚动。也能在 /settings 改。
  "tuiMode": "fullscreen",

  // 输入框水平内边距，取值 0-3。
  "editorPaddingX": 0,

  // 按模型设启动思考等级，键为 provider/modelId。也能在 /settings 改。
  "modelThinkingLevels": {},

  // 自动压缩。enabled 是总开关；reserveTokens 预留回复 token（16384）；keepRecentTokens 保留最近 token（20000）；modelOverrides 按模型覆盖。
  "compaction": {
    "enabled": true
  },

  // 补全下拉可见条数，取值 3-20。
  "autocompleteMaxVisible": 5,

  // 退出全屏打印什么。transcript 打完整记录；resume-hint 打恢复提示。
  "fullscreenExitOutput": "transcript",

  // 全屏滚动条。auto、always、hidden。
  "fullscreenScrollbar": "hidden",

  // 全屏下选中即复制。
  "fullscreenCopyOnSelect": false,

  // 全屏滚轮每格行数。auto 自适应，也可取 1-100。
  "fullscreenWheelScrollLines": "auto",

  // codemode 呈现方式。on 时其他工具照常声明给模型；only 时内置与扩展工具全部隐藏，模型只能经脚本调用。
  // inlineBudget 是声明预算，默认 3000。内置扩展 mcp、llama.cpp、codemode、tool-search 默认加载，用 -builtin:<name> 关掉。
  "codemode": {
    "mode": "only",
    "inlineBudget": 5000
  },

  // 启动时启用的工具。+name 加，-name 减。默认 read、bash、edit、write；+codemode 打开 codemode 脚本。
  "defaultTools": [
    "+codemode"
  ],

  // 记录里的提示开关，四项默认都关。cacheMisses 提示明显缓存未命中；cacheWarming 提示保温请求的成本；
  // compactionCosts 提示压缩与分支摘要的成本；reasoningDrops 提示 provider 丢弃 reasoning 项。也能在 /settings 的 Notices 改。
  "notices": {
    "cacheMisses": true,
    "cacheWarming": true,
    "compactionCosts": true,
    "reasoningDrops": true
  },

  // 更新后显示精简 changelog，扩展包压成每包一行。
  "collapseChangelog": true,

  // true 隐藏启动头与资源列表；header 只隐藏模型范围行与资源列表。
  "quietStartup": false,

  // 终端内联图片渲染。当前终端不支持时设 false，避免显示乱码。
  "terminal": {
    "showImages": false
  }
}
```

三个模型字段不填，首次启动会引导选择。字段全表与取值见 pi 文档：<https://pi.dev/docs>。

### 音效（可选）

```bash
mkdir -p ~/.pi/agent/sounds
cp config/sounds/hey_listen_navi.wav ~/.pi/agent/sounds/
```

不要提示音就跳过这步，删掉 `settings.json` 里的 `sounds` 字段。

### pi-blackhole

配置文件是 `~/.pi/agent/pi-blackhole/pi-blackhole-config.json`。pi-blackhole 首次加载时按默认值生成，不用手工建。

日常调节用 `/blackhole settings`，压缩模式、阈值、记忆开关都在面板里，保存即生效。worker 模型不在面板里，只能改配置文件。

```bash
mkdir -p ~/.pi/agent/pi-blackhole
cp config/pi-blackhole/pi-blackhole-config.json ~/.pi/agent/pi-blackhole/
```

模板里的 provider 与模型 id 都是占位符，换成你自己的。worker 用一个便宜的小模型就够。字段含义与默认值见 [`pi-blackhole`](https://www.npmjs.com/package/pi-blackhole)。

### pi-web-search-lite

```bash
mkdir -p ~/.pi/agent/pi-web-search-lite
cp config/pi-web-search-lite/config.json ~/.pi/agent/pi-web-search-lite/
```

模板里的 API key 全换成占位符。字段含义见 [`pi-web-search-lite`](https://www.npmjs.com/package/pi-web-search-lite)。

API key 在 exa.ai、jina.ai、tavily.com、firecrawl.dev、brave.com/search/api、perplexity.ai 申请。也可以用环境变量，形如 `EXA_API_KEY`。环境变量优先。

GitHub 链接默认交给 `gh`，先跑 `gh auth login`。不想走 gh，把 `handlers.github.enabled` 设为 `false`。

### pi-herdr-subagents-lite

把 subagent 放到 herdr pane 里跑，每个 subagent 是一个独立 pi 进程。本机要先装好 herdr，pi 也要在 herdr pane 内运行，否则调用报 `not_in_herdr`。测试过 herdr 0.9.5 与 pi 1.4.0。herdr 自身配置见 [herdr](#herdr)。

安装时不能加 `-l`。`-l` 只写项目级设置，子进程换个工作区就读不到这个扩展包：

```bash
pi install npm:pi-herdr-subagents-lite
```

配置文件在 `~/.pi/agent/pi-herdr-subagents-lite/config.json`，不建就用默认值。

profile 放在 `~/.pi/agent/pi-herdr-subagents-lite/profiles/`，扩展只读该目录下的 `*.md`。`examples/` 里是自带示例，扩展每次加载都会重置这个目录，要用就先复制到上一层。新机器上 `examples/` 在扩展加载时才生成，所以先启动一次 pi 或跑 `/reload`：

```bash
cd ~/.pi/agent/pi-herdr-subagents-lite/profiles && cp examples/worker.md worker.md
```

### AGENTS.md

[config/AGENTS.md](config/AGENTS.md) 常驻上下文，规定决策权、工程取舍、授权边界和个人偏好。项目特有的约定写在项目自己的 `AGENTS.md` 里。

```bash
cp config/AGENTS.md ~/.pi/agent/AGENTS.md
```

### 技能

按当前要解决的问题选用，不是一套依次执行的流程。pi 把技能名和描述提供给模型，由模型按需读取正文。也可以用 `/skill:名称` 显式调用。

| 当前的问题 | 技能 | 触发 | 用途 |
|------------|------|------|------|
| 漏掉了什么？ | `discover` | 模型 | 从真实任务、绕行和被放弃的操作中发现值得解决的问题 |
| 为什么会这样？ | `diagnose` | 模型 | 对照正常和异常情况，区分根因、诱因和症状 |
| 别人怎么解决？ | `research` | 模型 | 寻找跨领域先例，核对原始证据与适用条件 |
| 能否换种做法？ | `design` | 模型 | 从目标重新设计，判断哪些工作可以替代、合并或省掉 |
| 改善可靠吗？ | `experiment` | 模型 | 设计对照实验，判断收益、代价和泛化范围 |
| 改动会破坏什么？ | `review` | 模型 | 审查代码、提交或 PR，找出可触发的缺陷 |
| 怎么写清楚？ | `write` | 模型 | 撰写或修改文档、README、报告和提示词 |
| 如何提取文档？ | `mineru-ocr` | 模型 | 用 MinerU 在线把 PDF、Office 文档或图片转为 Markdown |

复制需要的整个目录，连同其中的脚本或资料。比如只装 `design`：

```bash
mkdir -p ~/.pi/agent/skills
cp -r skills/design ~/.pi/agent/skills/
```

`mineru-ocr` 还需要在 mineru.net 申请 API token。脚本优先读 `MINERU_API_TOKEN`，其次读 `~/.pi/agent/skills/mineru-ocr/token.txt`。

### 提示模板

模板由用户显式调用。把需要的文件放进 `~/.pi/agent/prompts/`，运行 `/reload`。

```bash
mkdir -p ~/.pi/agent/prompts
cp -i prompts/*.md ~/.pi/agent/prompts/
```

- **换个思路**：原始需求清楚时，直接用 `/new` 开新会话，重发原话。需求散在多轮对话里时，先用 `/brief` 提取任务，再用 `/copy` 复制，开新会话粘贴。
- **独立验收**：在未参与实现的新会话里用 `/audit 原始要求的位置 交付物的位置`。只给复现所需的材料，不带开发者结论。
- **挑战方案**：定方案前用 `/challenge`，找出最薄弱的假设和最好的替代方案。

模板不会清空对话。`/new` 也不会隔离工作区、项目指令或扩展注入的记忆。

比较两版指令可以用[盲评脚本](scripts/blind.md)。

### 用链接代替复制（可选）

复制后，本机配置与仓库互不影响。使用符号链接时，两处共用同一份文件。在本机编辑会改动仓库，切换分支或拉取更新也会改变本机可用的资源。

| 本机链接 | 仓库中的目标 | 启用方式 |
|----------|--------------|----------|
| `~/.pi/agent/AGENTS.md` | `config/AGENTS.md` | 默认 |
| `~/.pi/agent/skills/` | `skills/` | 默认 |
| `~/.pi/agent/prompts/` | `prompts/` | Bash 加 `--prompts`，PowerShell 加 `-Prompts` |

脚本链接整个目录，不合并文件。想保留其他本地模板时，按上一节单独复制。已有前两个链接时，重跑下面的命令即可补上 `prompts/`。

```bash
bash scripts/link-agent-resources.sh --prompts -n  # 预览
bash scripts/link-agent-resources.sh --prompts     # 创建链接
```

本地目录和真源都能换，不限于 pi 和本仓库：

```bash
bash scripts/link-agent-resources.sh \
  -l /path/to/local-agent-dir \
  -s /path/to/source-repo
```

Windows 原生 PowerShell：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\link-agent-resources.ps1 -Prompts -DryRun
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\link-agent-resources.ps1 -Prompts
```

自定义真源时，`AGENTS.md` 可放在根目录或 `config/` 下。`skills/` 和可选的 `prompts/` 放在根目录。PowerShell 用 `-Local` 和 `-Source` 指定路径。

脚本跳过已指向目标的链接，把要替换的实体文件或目录备份到本地目录旁的 `<目录名>.backup-<时间戳>/`。创建链接或更新资源后，在已打开的 pi 会话里运行 `/reload`。

注意：

- Windows 先开开发者模式，否则建不出真符号链接，两种脚本都一样
- pi 正在运行时 `skills` 被占用，替换会失败，先退出 pi
- 移动或重命名真源目录后链接失效，重跑脚本即可

### herdr

路径：Windows 是 `%APPDATA%\herdr\config.toml`，macOS 与 Linux 是 `~/.config/herdr/config.toml`。

```bash
mkdir -p ~/AppData/Roaming/herdr            # macOS 与 Linux 换成 ~/.config/herdr
cp config/herdr/config.toml ~/AppData/Roaming/herdr/
```

模板设了主题 one-dark 与 system 通知，关掉了提示音。yazi 与 lazygit 绑在 `alt+f`、`alt+g` 上开 popup，加 `shift` 直接开 pane，不用先按 `ctrl+b` 前缀。没装 yazi 或 lazygit，就删掉对应的 `[[keys.command]]` 块。

`new_cwd = "follow"` 让新 pane、tab、workspace 继承源 pane 或 workspace 的工作目录，没有源就落在 `$HOME`。改成 `"current"` 则从 herdr 进程的工作目录启动，不继承源 pane。

`host_cursor = "native"` 用原生光标，Windows 上中文输入法的候选框才定位得对。其他平台删掉这行。

改完用 `herdr config check` 校验。

### yazi

路径：Windows 是 `%APPDATA%\yazi\config\`，macOS 与 Linux 是 `~/.config/yazi/`。

```bash
mkdir -p ~/AppData/Roaming/yazi/config      # macOS 与 Linux 换成 ~/.config/yazi
cp config/yazi/*.toml ~/AppData/Roaming/yazi/config/
```

`yazi.toml` 调栏宽比与行模式，`keymap.toml` 把 `T` 绑到预览栏最大化，`theme.toml` 指定 One Dark 配色，`package.toml` 锁插件与配色版本。

插件与配色都不进仓库，按 `package.toml` 装：

```bash
cd ~/AppData/Roaming/yazi/config && ya pkg install
```

加插件用 `ya pkg add owner/name`，`name` 别带 `.yazi` 后缀，带了报 `must be in kebab-case`。

`*.md` 预览走 faster-piper，再由它调 `glow`。两者都要在 PATH 上，faster-piper 还要求 Yazi 26.8.15+。Windows 上 faster-piper 经 POSIX shell 跑命令，需要 Git for Windows 的 `usr\bin` 在 PATH 里。不要 markdown 预览，就删掉 `yazi.toml` 的 `[[plugin.prepend_previewers]]` 块与 `package.toml` 的 faster-piper 依赖。

模板只改了 windows 那条 opener，unix 那条仍走 `$EDITOR`。

### lazygit

路径：Windows 读 `%LOCALAPPDATA%\lazygit\config.yml`，也认 `%APPDATA%\lazygit\config.yml`；Linux 是 `~/.config/lazygit/config.yml`，macOS 是 `~/Library/Application Support/lazygit/config.yml`。

```bash
mkdir -p ~/AppData/Roaming/lazygit
cp config/lazygit/config.yml ~/AppData/Roaming/lazygit/
```

模板改了圆角边框、侧栏宽度、diff 换行与时间格式，关了启动弹窗与退出确认，自动拉取间隔设为 90 秒。`nerdFontsVersion: "3"` 要求终端装 Nerd Font v3，没有就删掉这行。

`os.editCommand` 换成自己的编辑器。`os.openCommand` 的 `explorer` 与 `os.copyToClipboardCommand` 的 `clip` 是 Windows 专用，其他平台删掉这两行。`editCommandTemplate` 带 `--wait`，只对 Zed、Code 这类关闭后才返回的编辑器成立。

### Windows 环境

pi 找 bash 的顺序：`settings.json` 的 `shellPath` → `%ProgramFiles%\Git\bin\bash.exe` → `%ProgramFiles(x86)%\Git\bin\bash.exe` → PATH 上的 `bash.exe`。装了 Git 却报找不到 bash，先跑 `where bash` 看排在第一个的路径。修法二选一：把 `C:\Program Files\Git\bin` 提到 PATH 最前，或在 `settings.json` 里写死：

```json
"shellPath": "C:\\Program Files\\Git\\bin\\bash.exe"
```

Windows 上顺手把 git 配好：

```bash
git config --global core.autocrlf input    # 仓库统一存 LF
git config --global core.quotepath false   # 中文文件名正常显示
git config --global core.symlinks true     # 认识符号链接
```

老仓库要逐个补 `git config core.symlinks true`。

批处理脚本要存成 CRLF，否则 cmd 解析出错。写进全局 attributes：

```bash
mkdir -p ~/.config/git
cat >> ~/.config/git/attributes <<'EOF'
*.bat  text eol=crlf
*.cmd  text eol=crlf
*.ps1  text eol=crlf
EOF
```

要让 `ln -s` 建真符号链接，先开 Windows 开发者模式，或以管理员身份运行。`winsymlinks` 必须是 `MSYS` 的第一项，放后面不生效：

```bash
echo 'export MSYS="winsymlinks:nativestrict${MSYS:+,$MSYS}"' >> ~/.bashrc
```

重开终端生效。

## 文档

| 路径 | 内容 |
|------|------|
| [`config/settings.json`](config/settings.json) | pi 全局设置模板 |
| [`config/AGENTS.md`](config/AGENTS.md) | 全局编程规范 |
| [`config/pi-blackhole/`](config/pi-blackhole/) | 记忆与压缩配置 |
| [`config/pi-web-search-lite/`](config/pi-web-search-lite/) | 搜索 handler 与 API key |
| [`config/herdr/`](config/herdr/)、[`config/yazi/`](config/yazi/)、[`config/lazygit/`](config/lazygit/) | 终端工具配置 |
| [`config/sounds/`](config/sounds/) | 任务完成提示音 |
| [`skills/`](skills/) | 按任务加载的技能 |
| [`prompts/`](prompts/) | 交接、验收与挑战模板 |
| [`scripts/`](scripts/) | 资源链接脚本和[指令盲评工具](scripts/blind.md) |

pi 自身的文档：<https://pi.dev/docs>。

## 参与贡献

新增指令前，先看真实任务中反复缺少什么。缺知识补资料，缺操作配工具，缺反馈做检查。重复的请求写成模板；需要模型按任务选择的专业判断才写成技能。

- 改配置前先在本机跑通，提交时附上 `pi --version` 输出
- 密钥、token、本机路径不进仓库，一律用占位符
- 提交信息用 Conventional Commits，一条提交只做一类改动
- 运行 `uv run --no-project python -B -m unittest discover -s tests`，检查两份技能表和盲评脚本。测试不调用模型。

## 许可证

MIT，版权所有者 setwhite，全文见 [LICENSE](LICENSE)。
