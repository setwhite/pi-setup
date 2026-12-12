---
name: docs-readme
disable-model-invocation: true
description: 编写或同步中英文 README。
---

# README 写作

目标：让陌生人 30 秒内判断是否适合自己，装完后能跑通一次。

## 骨架

Install、Usage、License 必备。其余按需保留，顺序如下：

- Install：3 行内安装命令，另附验证命令和预期输出
- Quick start：最小示例与结果
- Why：3 到 5 行说明痛点
- Features：最多 6 条，每条一句
- Usage：工具、命令或快捷键，每项一行
- Configuration：最小配置，细节链接到已有文档
- Docs：路径和一句话简介
- Contributing
- License：SPDX 全名、版权所有者、LICENSE 链接


## 硬规则

- H1 下用 120 字符以内的一句话写清受众、用途和问题。超过 100 行时，定义后加覆盖全部二级标题的目录
- 终端输出用代码块，图片只用于封面和 GUI。除必要示例外，代码块不超过 15 行
- 只改 README 及引用图片。许可证和版权所有者以项目文件为准，缺失先问

## 步骤

1. 查包清单、入口与 `--help`，核对命令、键位和默认值
2. 先写英文 `README.md`。实跑安装与示例，填入真实输出。无专用验证命令时用状态命令
3. 同步 `README.zh-CN.md`，章节、命令和示例对应，不留占位符。其他语言用 `README.<BCP47>.md`

## 验收

```bash
uv run python scripts/check_readme.py "<项目根目录>/README.md" "<项目根目录>/README.zh-CN.md"
```

在本 skill 目录运行，传绝对路径。两份文件都须通过，跳过不算。
