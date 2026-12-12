---
name: docs-maintain
disable-model-invocation: true
description: 巡检并维护项目文档与代码注释。
---

# 文档维护

只改 `docs/**`、根目录 `AGENTS.md` 和代码注释。其他根文档与逻辑问题只报告。

## 1. 机械巡检

在本 skill 目录运行，传入项目根目录的绝对路径：

```bash
uv run python scripts/check_docs.py "<项目根目录>"
```

按文件整理脚本报告的断链、标题、索引与 spec 绑定问题。

## 2. 语义对账

- 对照代码、配置和 `--help` 核对路径、符号、命令与默认值。术语以所属业务域的 GLOSSARY 为准
- 标出已解决的未决项、多余或过时的注释，以及适合改由脚本或测试检查的规则

## 3. 修复与收尾

- 直接修断链、标题层级和已核实的事实偏差
- 移动、删除、合并、重写章节或扩大范围前，列清单请用户确认。归属见 `../rules-project-docs/SKILL.md`
- 重跑巡检。按文档、注释和代码疑点汇报改动、保留原因与遗留项，不另存报告
