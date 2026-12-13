---
name: docs-readme
disable-model-invocation: true
description: 编写或同步中英文 README。
---

# README 写作

让新用户在 30 秒内判断是否适用，装完能跑通示例。

只改 README 和引用图片。查包清单、入口和 `--help`，核对命令、键位和默认值。许可证和版权所有者以项目文件为准，缺失先问。

1. 先写英文。标题下用一句话写清受众、用途和问题
2. 安装命令不超过 3 行。实跑安装、验证和最小示例，附输出。无验证命令时用状态命令
3. 用法按工具、命令或快捷键逐项写。配置只给最小示例，细节链接到文档。许可写 SPDX 全名、版权所有者和 LICENSE 链接
4. 同步中文，逐项核对章节、命令和示例，不留占位符。其他语言用 `README.<BCP47>.md`

按需用 3 到 5 行说明痛点，功能最多 6 条，每条一句。终端输出用代码块，图片只用于封面和 GUI。除必要示例外，代码块不超过 15 行。

## 验收

```bash
uv run --no-project python scripts/check_readme.py "<项目根目录>/README.md" "<项目根目录>/README.zh-CN.md"
```

在本 Skill 目录运行，传绝对路径。两份文件都须通过。
