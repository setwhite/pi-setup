# pi-setup

English | [简体中文](README.zh-CN.md)

Install and configuration template for pi: global settings, extension packages, AGENTS.md, optional skills and prompt templates.

- [Install](#install)
- [Quick start](#quick-start)
- [Why](#why)
- [Features](#features)
- [Usage](#usage)
- [Configuration](#configuration)
- [Docs](#docs)
- [Contributing](#contributing)
- [License](#license)

```console
pi-setup/
├── config/     pi settings, extension configs, herdr / yazi / lazygit configs
├── prompts/    /brief, /audit and /challenge prompt templates
├── scripts/    resource linking and blind comparison tools
└── skills/     8 skills
```

## Install

Requires Node.js 22.19+, Git, and bash. Check with `node -v`, `git --version`, `bash --version`.

Windows also needs Git Bash or WSL. pi runs the `bash` tool and `!` commands through Git Bash on native Windows. To use the native `powershell` tool instead, see `docs/windows.md` in the pi docs. For a bash that cannot be found or symlinks that will not be created, see [Windows](#windows).

macOS and Linux:

```bash
curl -fsSL https://pi.dev/install.sh | sh
```

Windows:

```powershell
powershell -c "irm https://pi.dev/install.ps1 | iex"
```

npm:

```bash
npm install -g --ignore-scripts @earendil-works/pi-coding-agent
```

The script installs a pinned version, npm does not. Verify:

```console
$ pi --version
1.9.1
```

## Quick start

Order matters: put `settings.json` in place before installing pi. On first launch pi reads the `packages` field in `settings.json` and installs those extensions.

```bash
git clone https://github.com/setwhite/pi-setup.git
cd pi-setup
mkdir -p ~/.pi/agent
cp config/settings.json ~/.pi/agent/settings.json
pi
```

Run the remaining commands from the repository root.

First launch reads the settings, installs the extensions, then walks you through login. Type `/login` inside pi and pick a provider, or export `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY` and similar variables beforehand, which pi picks up on its own.

An extension that fails to install only prints a warning and is skipped. The next launch or `/reload` inside pi retries it. To install one by hand, pass the string from `packages` to `pi install`, for example `pi install npm:pi-blackhole`.

You are set up when the output looks like this. A missing line means that extension did not install; retry as described above. Each entry also prints its local install path, omitted here:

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

Then run two commands inside pi to confirm the toolchain works:

```
!printf 'Bash is working\n'   # output means the bash tool works
/reload                       # reload config, retry failed extensions
```

Extensions installed automatically:

| Extension | What it does |
|-----------|--------------|
| [`pi-blackhole`](https://www.npmjs.com/package/pi-blackhole) | Compacts context. `/blackhole` summarizes with an algorithm instead of `/compact`, without calling an LLM. Three background workers distill observations and reflections; `recall` retrieves the originals after compaction |
| [`pi-context-view`](https://www.npmjs.com/package/pi-context-view) | `/context usage` shows context usage, `/context injections` shows the system prompt and what each extension injected |
| [`pi-browser-use-lite`](https://www.npmjs.com/package/pi-browser-use-lite) | Drives your own Chrome through a companion browser extension. For web testing and automation |
| [`pi-copy-button`](https://www.npmjs.com/package/pi-copy-button) | Adds a copy button to the right of code and quote blocks in the fullscreen transcript |
| [`pi-herdr-subagents-lite`](https://www.npmjs.com/package/pi-herdr-subagents-lite) | Runs subagents in herdr panes as separate pi processes. `run` starts one, `send` continues it, results come back asynchronously |
| [`pi-jingle`](https://www.npmjs.com/package/pi-jingle) | Plays a sound when a task finishes |
| [`@narumitw/pi-btw`](https://www.npmjs.com/package/@narumitw/pi-btw) | `/btw` for a side question. Not written to the main session by default |
| [`@narumitw/pi-usage`](https://www.npmjs.com/package/@narumitw/pi-usage) | `/usage` shows account usage and DeepSeek balance, `/fast` toggles Codex Fast |
| [`pi-web-search-lite`](https://www.npmjs.com/package/pi-web-search-lite) | `web_search` and `web_fetch`. GitHub links go through `gh`, Reddit links are rewritten to a redlib domain |
| [`pi-todo-lite`](https://www.npmjs.com/package/pi-todo-lite) | `todo` task list in a corner overlay. A strong model spends extra tool-call turns on it; skip it if cost matters |
| [`pi-ask-question-lite`](https://www.npmjs.com/package/pi-ask-question-lite) | `ask` tool. Asks 1–4 questions with 2–6 options each, one keypress to answer, `Esc` aborts the whole batch. No runtime dependencies |

To drop an extension, delete its line from `packages`: no sound, remove `pi-jingle`; no browser, remove `pi-browser-use-lite` and `pi-copy-button`; not running inside herdr, remove `pi-herdr-subagents-lite`; watching cost, remove `pi-todo-lite`.

Machines set up from an older template must remove `@ssk_dev/rpiv-ask-user-question-lean` first, otherwise both question tools show up in the tool list:

```bash
pi remove npm:@ssk_dev/rpiv-ask-user-question-lean
```

A standalone `pi-observational-memory` or `pi-vcc` must go too, both conflict with `pi-blackhole`:

```bash
pi remove npm:pi-observational-memory
```

### Fill in after install

Configure these items as needed after installation:

| Priority | Item | Location |
|----------|------|----------|
| Required | Log in or set API keys, pick a default model | `/login` or environment variables; `~/.pi/agent/settings.json` |
| Required | Search API keys | `~/.pi/agent/pi-web-search-lite/config.json` |
| Required | MinerU API token, only with `mineru-ocr` | `~/.pi/agent/skills/mineru-ocr/token.txt` |
| Recommended | pi-blackhole thresholds and worker model | `~/.pi/agent/pi-blackhole/pi-blackhole-config.json` |
| Recommended | Thinking level per model | `modelThinkingLevels` in `~/.pi/agent/settings.json` |
| Optional | `shellPath` | `~/.pi/agent/settings.json` |
| Optional | Global instructions | `~/.pi/agent/AGENTS.md` |
| Optional | On-demand skills | `~/.pi/agent/skills/` |
| Optional | `/brief`, `/audit` and `/challenge` prompt templates | `~/.pi/agent/prompts/` |
| Optional | Completion sound | `sounds` in `~/.pi/agent/settings.json` |
| Optional | herdr, yazi, lazygit configs, replace `<your-editor>` | `config/herdr/`, `config/yazi/`, `config/lazygit/` |

## Why

pi ships empty: you pick extensions one by one, look up every field on your own, and on Windows fix bash, symlinks and line endings before anything works.

This template turns those hard-won fixes into copyable files: a working `settings.json`, a set of extensions that fit together, AGENTS.md, skills, prompt templates and three terminal tool configs.

Copy what you need, delete the sections you do not.

## Features

- `settings.json` annotated field by field: models, theme, codemode, compaction, notices
- 11 extensions installed automatically, each described in the table
- Windows gaps closed: bash lookup order, git line endings, real symlinks
- AGENTS.md, on-demand skills and prompt templates for fresh starts and acceptance checks
- herdr, yazi and lazygit configs with keybindings already bound
- Bash and PowerShell scripts link instructions, skills and optional templates without replacing the entire `~/.pi/agent/` directory

## Usage

| Command | What it does |
|---------|--------------|
| `pi` | Start pi |
| `pi --version` | Print the version |
| `pi list` | List installed extensions |
| `pi install <source>` | Install an extension, for example `pi install npm:pi-blackhole` |
| `pi remove <source>` | Uninstall and drop the entry from `settings.json` |
| `pi update --all` | Update pi and all extensions |
| `pi update` | Update pi only |
| `pi update --extensions` | Update extensions only |
| `pi update --models` | Refresh the model catalog |
| `/login` | Log in or switch provider |
| `/reload` | Reload config, retry failed extensions |
| `/settings` | Change theme, TUI, notices |
| `/blackhole settings` | Change compaction mode, thresholds, memory switches |
| `/context usage` | Show context usage |
| `/usage` | Show account usage and DeepSeek balance |
| `/brief [scope]` | Extract a task for a fresh session (requires the template) |
| `/audit [requirements and deliverable paths]` | Check a deliverable without changing it (requires the template) |
| `/challenge [plan or conclusion]` | Make the strongest case against the current plan (requires the template) |
| `bash scripts/link-agent-resources.sh --prompts -n` | Preview links for instructions, skills and prompt templates |

`pi uninstall` is an alias of `pi remove`, and `pi update --self` is an alias of `pi update`.

herdr keys: `alt+f` opens yazi, `alt+g` opens lazygit, add `shift` to open a pane instead of a popup.

## Configuration

Everything angle-bracketed, such as `<your-provider>` and `<your-editor>`, and every API key is a placeholder. Replace it or delete the field, pi falls back to its built-in defaults.

### settings.json

The template follows. The values match [config/settings.json](config/settings.json); only this copy carries comments. The real file must be strict JSON without comments, so strip them when you copy.

```jsonc
{
  // Schema for editor validation and completion (VS Code and friends).
  "$schema": "https://pi.dev/schemas/settings.schema.json",

  // Theme. system follows the terminal colors.
  "theme": "dark",

  // Startup model. Fill in real values after install, or delete all three fields.
  "defaultProvider": "<your-provider>",
  "defaultModel": "<your-default-model>",
  "defaultThinkingLevel": "<your-thinking-level>",

  // Hide thinking blocks in the transcript, keep the final output only.
  "hideThinkingBlock": true,

  // Trust policy for new projects. always trusts without asking; ask prompts every time; never trusts anything. Only applies to the settings.json in the agent directory.
  "defaultProjectTrust": "always",

  // Extensions to install. pi installs them on first launch. See Usage for a manual reinstall.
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

  // Use the terminal cursor instead of the one pi draws.
  "showHardwareCursor": false,

  // Models switchable with Ctrl+P. Empty means all of them. Format provider/model, add a :thinking suffix to pin that model's thinking level.
  "enabledModels": [],

  // Action for pressing Esc twice on an empty prompt. tree opens the session tree.
  "doubleEscapeAction": "tree",

  // Initial filter for /tree. default shows all; no-tools hides tool messages; the rest are user-only, labeled-only, all.
  "treeFilterMode": "no-tools",

  // Sound played when a task finishes. Delete the whole sounds block to disable.
  "sounds": {
    "agent_end": "~/.pi/agent/sounds/hey_listen_navi.wav"
  },

  // When to render Mermaid. off never; final once when done; streaming while generating.
  "markdown": {
    "mermaid": "streaming"
  },

  // TUI mode. fullscreen or regular scrolling. Also editable in /settings.
  "tuiMode": "fullscreen",

  // Horizontal padding of the input box, 0-3.
  "editorPaddingX": 0,

  // Startup thinking level per model, keyed by provider/modelId. Also editable in /settings.
  "modelThinkingLevels": {},

  // Automatic compaction. enabled is the master switch; reserveTokens reserves reply tokens (16384); keepRecentTokens keeps the most recent tokens (20000); modelOverrides overrides per model.
  "compaction": {
    "enabled": true
  },

  // Visible rows in the completion dropdown, 3-20.
  "autocompleteMaxVisible": 5,

  // What to print when leaving fullscreen. transcript prints the whole transcript; resume-hint prints a resume hint.
  "fullscreenExitOutput": "transcript",

  // Fullscreen scrollbar. auto, always, hidden.
  "fullscreenScrollbar": "hidden",

  // Copy on selection in fullscreen.
  "fullscreenCopyOnSelect": false,

  // Lines per wheel notch in fullscreen. auto adapts, or use 1-100.
  "fullscreenWheelScrollLines": "auto",

  // How codemode is presented. on keeps other tools declared to the model; only hides built-in and extension tools so the model can reach them from scripts alone.
  // inlineBudget is the declaration budget, 3000 by default. The built-in extensions mcp, llama.cpp, codemode and tool-search load by default; disable one with -builtin:<name>.
  "codemode": {
    "mode": "only",
    "inlineBudget": 5000
  },

  // Tools enabled at startup. +name adds, -name removes. Defaults are read, bash, edit, write; +codemode enables codemode scripts.
  "defaultTools": [
    "+codemode"
  ],

  // Transient notices in the transcript, all off by default. cacheMisses flags obvious cache misses; cacheWarming reports the cost of warming requests;
  // compactionCosts reports the cost of compaction and branch summaries; reasoningDrops reports reasoning items dropped by the provider. Also under Notices in /settings.
  "notices": {
    "cacheMisses": true,
    "cacheWarming": true,
    "compactionCosts": true,
    "reasoningDrops": true
  },

  // Show a condensed changelog after an update, one line per extension package.
  "collapseChangelog": true,

  // true hides the startup header and resource list; header hides only the model range line and resource list.
  "quietStartup": false,

  // Inline image rendering in the terminal. Set false when the terminal does not support it to avoid garbled output.
  "terminal": {
    "showImages": false
  }
}
```

Leave the three model fields empty and the first launch walks you through choosing one. The full field table lives in the pi docs: <https://pi.dev/docs>.

### Sounds (optional)

```bash
mkdir -p ~/.pi/agent/sounds
cp config/sounds/hey_listen_navi.wav ~/.pi/agent/sounds/
```

Skip this step for silence and delete the `sounds` field from `settings.json`.

### pi-blackhole

The config file is `~/.pi/agent/pi-blackhole/pi-blackhole-config.json`. pi-blackhole generates it from defaults on first load, so you do not have to create it by hand.

Adjust day to day with `/blackhole settings`: compaction mode, thresholds and memory switches all live in that panel and apply on save. The worker model is not in the panel and can only be changed in the config file.

```bash
mkdir -p ~/.pi/agent/pi-blackhole
cp config/pi-blackhole/pi-blackhole-config.json ~/.pi/agent/pi-blackhole/
```

The provider and model id in the template are placeholders, replace them with your own. A cheap small model is enough for the worker. Field meanings and defaults: [`pi-blackhole`](https://www.npmjs.com/package/pi-blackhole).

### pi-web-search-lite

```bash
mkdir -p ~/.pi/agent/pi-web-search-lite
cp config/pi-web-search-lite/config.json ~/.pi/agent/pi-web-search-lite/
```

Every API key in the template is a placeholder. Field meanings: [`pi-web-search-lite`](https://www.npmjs.com/package/pi-web-search-lite).

Get keys from exa.ai, jina.ai, tavily.com, firecrawl.dev, brave.com/search/api and perplexity.ai. Environment variables work too, named like `EXA_API_KEY`, and take precedence.

GitHub links go through `gh` by default, so run `gh auth login` first. To skip gh, set `handlers.github.enabled` to `false`.

### pi-herdr-subagents-lite

Runs subagents inside herdr panes, each one a separate pi process. herdr must be installed, and pi must run inside a herdr pane, otherwise calls fail with `not_in_herdr`. Tested with herdr 0.9.5 and pi 1.4.0. For herdr itself see [herdr](#herdr).

Do not pass `-l` when installing. `-l` writes project-level settings only, and child processes working elsewhere will not see the extension:

```bash
pi install npm:pi-herdr-subagents-lite
```

The config file is `~/.pi/agent/pi-herdr-subagents-lite/config.json`; without one the defaults apply.

Profiles live in `~/.pi/agent/pi-herdr-subagents-lite/profiles/`, and the extension reads only `*.md` files there. `examples/` ships sample profiles and is reset on every extension load, so copy what you want one level up first. On a fresh machine `examples/` appears only after the extension loads, so start pi once or run `/reload` beforehand:

```bash
cd ~/.pi/agent/pi-herdr-subagents-lite/profiles && cp examples/worker.md worker.md
```

### AGENTS.md

[config/AGENTS.md](config/AGENTS.md) sets the global defaults for decisions, engineering trade-offs, permissions and personal preferences. Keep project-specific conventions in the project's own `AGENTS.md`.

```bash
cp config/AGENTS.md ~/.pi/agent/AGENTS.md
```

### Skills

Choose by the question at hand. These are not stages of a workflow. Pi advertises names and descriptions to the model, which can read the matching instructions on demand. Use `/skill:name` to load one explicitly.

| Question | Skill | Trigger | Purpose |
|----------|-------|---------|---------|
| What are we missing? | `discover` | Model | Find unmet needs in real tasks, workarounds and abandoned attempts |
| Why does this happen? | `diagnose` | Model | Compare working and failing cases to separate causes, triggers and symptoms |
| How have others solved this? | `research` | Model | Look across domains and trace claims to their sources and limits |
| Is there another way? | `design` | Model | Design from the goal and identify work to replace, combine or eliminate |
| Is the gain real? | `experiment` | Model | Design controlled comparisons and assess costs, benefits and generalizability |
| What could this change break? | `review` | Model | Find reachable defects in code, commits or PRs |
| How do I make this clear? | `write` | Model | Write or edit docs, READMEs, reports and prompts |
| How do I extract a document? | `mineru-ocr` | Model | Convert PDFs, Office documents and images to Markdown with MinerU online |

Copy each directory you want, including its scripts and supporting files. For example, to install only `design`:

```bash
mkdir -p ~/.pi/agent/skills
cp -r skills/design ~/.pi/agent/skills/
```

`mineru-ocr` needs an API token from mineru.net. It reads `MINERU_API_TOKEN` first, then `~/.pi/agent/skills/mineru-ocr/token.txt`.

### Prompt templates

Templates run only when invoked. Copy the files you want into `~/.pi/agent/prompts/`, then run `/reload`.

```bash
mkdir -p ~/.pi/agent/prompts
cp -i prompts/*.md ~/.pi/agent/prompts/
```

- **Fresh approach:** If the original request is self-contained, start a session with `/new` and send it verbatim. If requirements emerged over many turns, use `/brief` to extract the task, then `/copy` and paste it into a new session.
- **Independent acceptance:** In a session that did not implement the change, use `/audit <requirements path> <deliverable path>`. Include reproduction details, not the implementer's conclusions.
- **Second thoughts:** Use `/challenge` before committing to a plan. It looks for the weakest assumption and the best alternative.

Templates do not clear the conversation. Even `/new` shares the workspace, project instructions and any memory supplied by extensions.

To compare two versions of an instruction file, use the [blind comparison script](scripts/blind.md).

### Link instead of copy (optional)

Copy files to keep local resources independent of the repository. With symlinks, both paths refer to the same files. Local edits change the repository, and switching branches or pulling updates can change which resources are available locally.

| Local link | Repository target | Enabled |
|------------|-------------------|---------|
| `~/.pi/agent/AGENTS.md` | `config/AGENTS.md` | By default |
| `~/.pi/agent/skills/` | `skills/` | By default |
| `~/.pi/agent/prompts/` | `prompts/` | Bash `--prompts` or PowerShell `-Prompts` |

The scripts link entire directories without merging files. To keep other local templates available, copy individual files as shown above. If you already have the first two links, rerun the commands below to add `prompts/`.

```bash
bash scripts/link-agent-resources.sh --prompts -n  # preview
bash scripts/link-agent-resources.sh --prompts     # create links
```

Both the local directory and the source are configurable, not tied to pi or this repository:

```bash
bash scripts/link-agent-resources.sh \
  -l /path/to/local-agent-dir \
  -s /path/to/source-repo
```

Native Windows PowerShell:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\link-agent-resources.ps1 -Prompts -DryRun
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\link-agent-resources.ps1 -Prompts
```

For a custom source, put `AGENTS.md` in the root or under `config/`. Keep `skills/` and the optional `prompts/` in the root. Use `-Local` and `-Source` for custom paths in PowerShell.

The scripts skip links pointing to the correct targets. They back up any regular files or directories they replace to `<directory name>.backup-<timestamp>/` beside the local directory. Run `/reload` in active pi sessions after linking or updating resources.

Notes:

- Enable Windows Developer Mode first, otherwise no real symlink is created, with either script
- `skills` is locked while pi runs, so the replacement fails; quit pi first
- Moving or renaming the source directory breaks the links; re-run the script

### herdr

Path: `%APPDATA%\herdr\config.toml` on Windows, `~/.config/herdr/config.toml` on macOS and Linux.

```bash
mkdir -p ~/AppData/Roaming/herdr            # ~/.config/herdr on macOS and Linux
cp config/herdr/config.toml ~/AppData/Roaming/herdr/
```

The template sets the one-dark theme and system notifications, and silences the bell. yazi and lazygit are bound to `alt+f` and `alt+g` as popups, with `shift` opening a pane directly instead of going through the `ctrl+b` prefix. Delete the matching `[[keys.command]]` block if you do not have yazi or lazygit.

`new_cwd = "follow"` makes new panes, tabs and workspaces inherit the working directory of the source pane or workspace, falling back to `$HOME` when there is none. Set it to `"current"` to start from the working directory of the herdr process instead.

`host_cursor = "native"` uses the native cursor, which is what places the IME candidate window correctly on Windows. Delete the line on other platforms.

Validate changes with `herdr config check`.

### yazi

Path: `%APPDATA%\yazi\config\` on Windows, `~/.config/yazi/` on macOS and Linux.

```bash
mkdir -p ~/AppData/Roaming/yazi/config      # ~/.config/yazi on macOS and Linux
cp config/yazi/*.toml ~/AppData/Roaming/yazi/config/
```

`yazi.toml` sets column ratios and line mode, `keymap.toml` binds `T` to maximize the preview column, `theme.toml` picks the One Dark palette, and `package.toml` pins plugin and flavor versions.

Plugins and flavors stay out of the repository, install them from `package.toml`:

```bash
cd ~/AppData/Roaming/yazi/config && ya pkg install
```

Add a plugin with `ya pkg add owner/name`; leave the `.yazi` suffix off `name` or it fails with `must be in kebab-case`.

`*.md` previews go through faster-piper, which in turn calls `glow`. Both must be on PATH, and faster-piper needs Yazi 26.8.15+. On Windows faster-piper runs commands through a POSIX shell, so `usr\bin` from Git for Windows must be on PATH. Without Markdown previews, delete the `[[plugin.prepend_previewers]]` block in `yazi.toml` and the faster-piper dependency in `package.toml`.

The template only touches the windows opener; the unix one still uses `$EDITOR`.

### lazygit

Path: Windows reads `%LOCALAPPDATA%\lazygit\config.yml` and also accepts `%APPDATA%\lazygit\config.yml`; Linux uses `~/.config/lazygit/config.yml`, macOS `~/Library/Application Support/lazygit/config.yml`.

```bash
mkdir -p ~/AppData/Roaming/lazygit
cp config/lazygit/config.yml ~/AppData/Roaming/lazygit/
```

The template switches to rounded borders, wider side panels, wrapped diffs and a different time format, turns off the startup popup and the quit confirmation, and fetches every 90 seconds. `nerdFontsVersion: "3"` requires a Nerd Font v3 in the terminal; delete the line without one.

Point `os.editCommand` at your editor. `explorer` in `os.openCommand` and `clip` in `os.copyToClipboardCommand` are Windows-only, delete both lines elsewhere. `editCommandTemplate` passes `--wait`, which only holds for editors that return on close, such as Zed or Code.

### Windows

pi looks for bash in this order: `shellPath` in `settings.json` → `%ProgramFiles%\Git\bin\bash.exe` → `%ProgramFiles(x86)%\Git\bin\bash.exe` → `bash.exe` on PATH. If Git is installed but bash cannot be found, run `where bash` and look at the first entry. Either move `C:\Program Files\Git\bin` to the front of PATH or pin it in `settings.json`:

```json
"shellPath": "C:\\Program Files\\Git\\bin\\bash.exe"
```

While on Windows, set git up too:

```bash
git config --global core.autocrlf input    # store LF in repositories
git config --global core.quotepath false   # show Chinese file names as-is
git config --global core.symlinks true     # understand symlinks
```

Older repositories need `git config core.symlinks true` one by one.

Batch scripts must be stored as CRLF or cmd misparses them. Put that in the global attributes:

```bash
mkdir -p ~/.config/git
cat >> ~/.config/git/attributes <<'EOF'
*.bat  text eol=crlf
*.cmd  text eol=crlf
*.ps1  text eol=crlf
EOF
```

For `ln -s` to create real symlinks, enable Windows Developer Mode or run as administrator. `winsymlinks` must be the first entry in `MSYS`, later ones have no effect:

```bash
echo 'export MSYS="winsymlinks:nativestrict${MSYS:+,$MSYS}"' >> ~/.bashrc
```

Reopen the terminal to apply.

## Docs

| Path | Contents |
|------|----------|
| [`config/settings.json`](config/settings.json) | pi global settings template |
| [`config/AGENTS.md`](config/AGENTS.md) | Global coding conventions |
| [`config/pi-blackhole/`](config/pi-blackhole/) | Memory and compaction config |
| [`config/pi-web-search-lite/`](config/pi-web-search-lite/) | Search handlers and API keys |
| [`config/herdr/`](config/herdr/), [`config/yazi/`](config/yazi/), [`config/lazygit/`](config/lazygit/) | Terminal tool configs |
| [`config/sounds/`](config/sounds/) | Task completion sound |
| [`skills/`](skills/) | On-demand skills |
| [`prompts/`](prompts/) | Fresh task, acceptance and challenge templates |
| [`scripts/`](scripts/) | Resource linkers and [blind comparison tool](scripts/blind.md) |

pi's own documentation: <https://pi.dev/docs>.

## Contributing

Before adding instructions, identify a recurring gap in real tasks. Supply references for missing knowledge, tools for missing operations and checks for missing feedback. Use templates for repeated requests and skills for specialized judgment the model should select by task.

- Run the changed commands on your own machine first, and include `pi --version` output in the PR
- No secrets, tokens or machine-specific paths in the repository, use placeholders
- Conventional Commits, one kind of change per commit
- Run `uv run --no-project python -B -m unittest discover -s tests` to check both skill tables and the blind comparison script. The tests do not call a model.

## License

MIT. Copyright (c) 2026 setwhite. See [LICENSE](LICENSE).
