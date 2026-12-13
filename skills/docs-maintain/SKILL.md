---
name: docs-maintain
disable-model-invocation: true
description: 巡检并维护项目文档与代码注释。
---

# 文档维护

只改 `docs/**`、根目录 `AGENTS.md` 和代码注释。其他根文档与逻辑问题只报告。

在本 Skill 目录运行，传绝对路径：

```bash
uv run --no-project python scripts/check_docs.py "<项目根目录>"
```

- 按 `../rules-project-docs/references/todo.md` 核对任务。旧格式只报告，不迁移
- 对照代码、配置和 `--help` 核实路径、符号、命令和默认值。术语以所属业务域的 GLOSSARY 为准
- 标出已解决的未决项、多余或过时的注释、可自动检查的规则
- 修断链、标题层级和已核实的错误。缺验收证据时只报告，不编造证据、不改任务状态
- 移动、删除、合并、重写章节或扩大范围前，列清单请用户确认。归属见 `../rules-project-docs/SKILL.md`
- 重跑巡检。分类说明改动、保留原因和遗留项，不另存报告
